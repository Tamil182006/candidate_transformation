import re

from models.extracted_record import ExtractedRecord
from models.field_models import Experience, Education

from normalization.names import normalize_name
from normalization.phones import normalize_phone
from normalization.skills import build_skill_objects

from normalization.common import (
    normalize_email,
    normalize_url,
    normalize_country
)

from merge.provenance import add_provenance
from normalization.skills import normalize_skill

from utils.constants import SOURCE_CONFIDENCE
from utils.logger import logger
from utils.error_handler import ErrorCollector


class NotesParser:

    def __init__(self, file_path):

        self.file_path = file_path
        self.error_handler = ErrorCollector()

    # ---------------------------------------------------------
    # File Handling
    # ---------------------------------------------------------

    def load_file(self):

        try:

            with open(self.file_path, "r", encoding="utf-8") as file:

                text = file.read()

            logger.info(f"Loaded recruiter notes: {self.file_path}")

            return text

        except FileNotFoundError:

            logger.warning(f"Recruiter notes not found: {self.file_path}")

        except Exception as e:

            logger.error(...)

            self.error_handler.add_error(
                source="csv",
                message="Failed parsing record",
                candidate=index,
                exception=e
            )   

        return ""

    def split_candidates(self, text):

        blocks = re.split(r"(?=Candidate:)", text)

        blocks = [block.strip() for block in blocks if block.strip()]

        logger.info(f"Found {len(blocks)} candidate blocks.")

        return blocks

    # ---------------------------------------------------------
    # Individual Extraction Methods
    # ---------------------------------------------------------

    def extract_name(self, text, record):

        match = re.search(r"Candidate:\s*(.+)", text)

        if not match:
            return

        name = normalize_name(match.group(1))

        if not name:
            return

        record.full_name = name

        add_provenance(
            record,
            field="full_name",
            value=name,
            source="notes",
            method="Regex Extraction"
        )

    def extract_email(self, text, record):

        match = re.search(
            r"[\w\.-]+@[\w\.-]+\.\w+",
            text,
            re.IGNORECASE
        )

        if not match:
            return

        email = normalize_email(match.group())

        if not email:
            return

        record.emails.append(email)

        add_provenance(
            record,
            field="emails",
            value=email,
            source="notes",
            method="Regex Extraction",
            validated=True
        )

    def extract_phone(self, text, record):

        match = re.search(
            r"(?:\+91[\s-]?)?[6-9]\d{9}",
            text
        )

        if not match:
            return

        phone = normalize_phone(match.group())

        if not phone:
            return

        record.phones.append(phone)

        add_provenance(
            record,
            field="phones",
            value=phone,
            source="notes",
            method="Regex Extraction",
            validated=True
        )

    def extract_experience(self, text, record):

        patterns = [
            r"working as (?:a|an)?\s*(.*?)\s+at\s+([A-Za-z0-9&.,\-\s]+?)(?:\.|,|\n)",
            r"works as (?:a|an)?\s*(.*?)\s+at\s+([A-Za-z0-9&.,\-\s]+?)(?:\.|,|\n)",
            r"currently employed as (?:a|an)?\s*(.*?)\s+at\s+([A-Za-z0-9&.,\-\s]+?)(?:\.|,|\n)"
        ]

        for pattern in patterns:

            match = re.search(pattern, text, re.IGNORECASE)

            if match:

                title = match.group(1).strip()
                company = match.group(2).strip()
                
                company = company.rstrip(".,")
                title = title.rstrip(".,")

                exp = Experience(
                    company=company,
                    title=title
                )

                record.experience.append(exp)

                record.headline = title

                add_provenance(
                    record,
                    "experience.company",
                    company,
                    "notes",
                    "Regex Extraction"
                )

                add_provenance(
                    record,
                    "experience.title",
                    title,
                    "notes",
                    "Regex Extraction"
                )

                add_provenance(
                    record,
                    "headline",
                    title,
                    "notes",
                    "Derived From Experience"
                )

                break

    def extract_skills(self, text, record):

        match = re.search(
            r"We discussed\s+(.+?)\.",
            text,
            re.IGNORECASE
        )

        if not match:
            return

        skill_text = match.group(1)

        skill_text = re.sub(
            r"^(his|her|their)\s+skills?\s+in\s+",
            "",
            skill_text,
            flags=re.IGNORECASE
        )

        skill_text = skill_text.replace(" and ", ",")

        skills = []

        for skill in skill_text.split(","):

            skill = skill.strip()

            skill = re.sub(
                r"^and\s+",
                "",
                skill,
                flags=re.IGNORECASE
            )

            skill = normalize_skill(skill)

            if skill:
                skills.append(skill)

        skill_objects = build_skill_objects(
            skills,
            SOURCE_CONFIDENCE["notes"],
            "notes"
        )

        record.skills.extend(skill_objects)

        for skill in skill_objects:

            add_provenance(
                record,
                "skills",
                skill.name,
                "notes",
                "Regex Extraction"
            )

    def extract_education(self, text, record):

        match = re.search(
            r"completed\s+(?:his|her)?\s*(B\.Tech|M\.Tech|B\.E|M\.S|BSc|MSc)\s+at\s+(.+?)(?:\.|,)",
            text,
            re.IGNORECASE
        )

        if not match:
            return

        degree = match.group(1).strip()

        institution = match.group(2).strip()

        institution = re.split(
            r"\s+with\s+|\s+and\s+",
            institution,
            maxsplit=1,
            flags=re.IGNORECASE
        )[0].strip()

        education = Education(
            institution=institution,
            degree=degree
        )

        record.education.append(education)

        add_provenance(
            record,
            "education.degree",
            degree,
            "notes",
            "Regex Extraction"
        )

        add_provenance(
            record,
            "education.institution",
            institution,
            "notes",
            "Regex Extraction"
        )

    def extract_links(self, text, record):

        linkedin = re.search(
            r"(linkedin\.com/[^\s]+)",
            text,
            re.IGNORECASE
        )

        if linkedin:

            url = normalize_url(
                linkedin.group(1).rstrip(".,;:")
            )

            record.links.linkedin = url

            add_provenance(
                record,
                "links.linkedin",
                url,
                "notes",
                "Regex Extraction"
            )

        github = re.search(
            r"(github\.com/[^\s]+)",
            text,
            re.IGNORECASE
        )

        if github:

            url = normalize_url(
                github.group(1).rstrip(".,;:")
            )

            record.links.github = url

            add_provenance(
                record,
                "links.github",
                url,
                "notes",
                "Regex Extraction"
            )

    def extract_location(self, text, record):

        match = re.search(
            r"prefers\s+(.+?)(?:\s+and|\.)",
            text,
            re.IGNORECASE
        )

        if not match:
            return

        city = match.group(1).strip()

        city = re.sub(
            r"^(a role in|role in|located in)\s+",
            "",
            city,
            flags=re.IGNORECASE
        )

        city = re.split(
            r"\s+and\s+",
            city,
            maxsplit=1,
            flags=re.IGNORECASE
        )[0].strip()

        record.location.city = city

        add_provenance(
            record,
            "location.city",
            city,
            "notes",
            "Regex Extraction"
        )

    def extract_extra_fields(self, text, record):

        patterns = {
            "strengths": r"strength is\s+(.*?)(?:\.|\n)",
            "weaknesses": r"lacks\s+(.*?)(?:\.|\n)",
            "notice_period": r"(\d+\s*days.*?)\s+notice",
            "expected_ctc": r"(\d+\s*LPA)",
            "communication": r"communication\s+(.*?)(?:\.|\n)",
            "certifications": r"holds\s+(.*?)\s+certification"
        }

        for key, pattern in patterns.items():

            match = re.search(pattern, text, re.IGNORECASE)

            if match:

                record.raw_data[key] = match.group(1).strip()

    # ---------------------------------------------------------
    # Candidate Parser
    # ---------------------------------------------------------

    def parse_candidate(self, block):

        record = ExtractedRecord(
            source="notes",
            parser_confidence=SOURCE_CONFIDENCE["notes"]
        )

        self.extract_name(block, record)

        self.extract_email(block, record)

        self.extract_phone(block, record)

        self.extract_experience(block, record)

        self.extract_skills(block, record)

        self.extract_education(block, record)

        self.extract_links(block, record)

        self.extract_location(block, record)

        self.extract_extra_fields(block, record)

        return record

    # ---------------------------------------------------------
    # Main Parser
    # ---------------------------------------------------------

    def parse(self):

        text = self.load_file()

        if not text:

            return []

        blocks = self.split_candidates(text)

        records = []

        for index, block in enumerate(blocks):

            try:

                records.append(
                    self.parse_candidate(block)
                )

            except Exception as e:

                logger.error(
                    f"Failed parsing candidate {index + 1}: {e}"
                )

        logger.info(
            f"Parsed {len(records)} recruiter note(s)."
        )

        return records