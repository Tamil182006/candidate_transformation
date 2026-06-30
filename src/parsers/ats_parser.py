import json

from models.extracted_record import ExtractedRecord
from models.field_models import (
    Experience,
    Skill
)

from normalization.names import normalize_name
from normalization.phones import normalize_phone
from normalization.skills import normalize_skill

from normalization.common import (
    normalize_email,
    normalize_url,
    normalize_country,
    normalize_company,
    normalize_title,
    normalize_city
)

from merge.provenance import add_provenance

from utils.constants import SOURCE_CONFIDENCE
from utils.logger import logger
from utils.helpers import safe_get
from utils.error_handler import ErrorCollector


class ATSParser:
    """
    Parses ATS JSON files and converts them into
    ExtractedRecord objects.
    """

    def __init__(self, file_path):
        self.file_path = file_path
        self.error_handler = ErrorCollector()

    def load_file(self):
        """
        Load ATS JSON.
        """

        try:

            with open(self.file_path, "r", encoding="utf-8") as file:

                data = json.load(file)

            logger.info(f"Loaded ATS JSON: {self.file_path}")

            return data

        except FileNotFoundError:

            logger.warning(f"ATS file not found: {self.file_path}")

        except json.JSONDecodeError:

            logger.error("Invalid ATS JSON.")

        except Exception as e:

            logger.error(...)

            self.error_handler.add_error(
                source="csv",
                message="Failed parsing record",
                candidate=index,
                exception=e
            )

        return []

    def parse_candidate(self, candidate):

        record = ExtractedRecord(
            source="ats",
            parser_confidence=SOURCE_CONFIDENCE["ats"]
        )

        # ---------------------------------------
        # Name
        # ---------------------------------------

        record.full_name = normalize_name(
            safe_get(candidate, "candidateName")
        )

        add_provenance(
            record,
            "full_name",
            record.full_name,
            "ats",
            "Direct Field Mapping"
        )

        # ---------------------------------------
        # Email
        # ---------------------------------------

        email = normalize_email(
            safe_get(candidate, "emailAddress")
        )

        if email:

            record.emails.append(email)

            add_provenance(
                record,
                "emails",
                email,
                "ats",
                "Email Normalization",
                validated=True
            )

        # ---------------------------------------
        # Phone
        # ---------------------------------------

        phone = normalize_phone(
            safe_get(candidate, "mobile")
        )

        if phone:

            record.phones.append(phone)

            add_provenance(
                record,
                "phones",
                phone,
                "ats",
                "E.164 Phone Normalization",
                validated=True
            )

        # ---------------------------------------
        # Location
        # ---------------------------------------

        city = normalize_city(
            safe_get(candidate, "city")
        )

        if city:

            record.location.city = city

            add_provenance(
                record,
                "location.city",
                city,
                "ats",
                "Direct Field Mapping"
            )

        country = normalize_country(
            safe_get(candidate, "country")
        )

        if country:

            record.location.country = country

            add_provenance(
                record,
                "location.country",
                country,
                "ats",
                "ISO Country Normalization"
            )

        # ---------------------------------------
        # Experience
        # ---------------------------------------

        company = normalize_company(
            safe_get(candidate, "organisation")
        )

        title = normalize_title(
            safe_get(candidate, "designation")
        )

        if company or title:

            exp = Experience(
                company=company,
                title=title
            )

            record.experience.append(exp)

            add_provenance(
                record,
                "experience.company",
                company,
                "ats",
                "Direct Field Mapping"
            )

            add_provenance(
                record,
                "experience.title",
                title,
                "ats",
                "Direct Field Mapping"
            )

            record.headline = title

            add_provenance(
                record,
                "headline",
                title,
                "ats",
                "Derived From Current Experience"
            )

        # ---------------------------------------
        # Years of Experience
        # ---------------------------------------

        years = safe_get(candidate, "experienceYears")

        if years:

            try:

                record.years_experience = float(years)

                add_provenance(
                    record,
                    "years_experience",
                    record.years_experience,
                    "ats",
                    "Direct Field Mapping"
                )

            except ValueError:

                pass

        # ---------------------------------------
        # Skills
        # ---------------------------------------

        skills = candidate.get("skills", [])

        if isinstance(skills, list):

            for skill in skills:

                canonical = normalize_skill(skill)

                skill_obj = Skill(
                    name=canonical,
                    confidence=SOURCE_CONFIDENCE["ats"],
                    sources=["ats"]
                )

                record.skills.append(skill_obj)

                add_provenance(
                    record,
                    "skills",
                    canonical,
                    "ats",
                    "Skill Canonicalization"
                )

        # ---------------------------------------
        # Links
        # ---------------------------------------

        linkedin = normalize_url(
            safe_get(candidate, "linkedin")
        )

        if linkedin:

            record.links.linkedin = linkedin

            add_provenance(
                record,
                "links.linkedin",
                linkedin,
                "ats",
                "URL Normalization"
            )

        github = normalize_url(
            safe_get(candidate, "github")
        )

        if github:

            record.links.github = github

            add_provenance(
                record,
                "links.github",
                github,
                "ats",
                "URL Normalization"
            )

        return record

    def parse(self):

        data = self.load_file()

        if not data:
            return []

        records = []

        for index, candidate in enumerate(data):

            try:

                records.append(
                    self.parse_candidate(candidate)
                )

            except Exception as e:

                logger.error(
                    f"Failed parsing ATS candidate {index}: {e}"
                )

        logger.info(
            f"Parsed {len(records)} candidate(s) from ATS."
        )

        return records