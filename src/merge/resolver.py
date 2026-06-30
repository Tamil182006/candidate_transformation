from copy import deepcopy
from models.canonical_profile import CanonicalProfile
from utils.constants import SOURCE_PRIORITY
from normalization.skills import normalize_skill
from utils.helpers import (
    remove_duplicates,
    average
)
from merge.canonicalizer import (
    canonical_company,
    canonical_title
)

class Resolver:
    """
    Responsible for merging multiple ExtractedRecord
    objects into one CanonicalProfile.
    """

    def __init__(self):

        pass

    # -----------------------------------------------------
    # Public API
    # -----------------------------------------------------
    def canonical_value(self, field, value):

        if value is None:
            return ""

        value = str(value).strip()

        if field.startswith("experience.company"):
            return canonical_company(value).lower()

        if field.startswith("experience.title"):
            return canonical_title(value).lower()

        if field == "headline":
            return canonical_title(value).lower()

        if field == "skills":
            return normalize_skill(value).lower()

        return value.lower()
    
    
    
    def compute_field_confidence(
        self,
        profile
    ):

        field_scores = {}

        for item in profile.provenance:

            field = item.field.split(".")[0]

            current = field_scores.get(field, 0)

            if item.confidence > current:

                field_scores[field] = item.confidence

        profile.field_confidence = field_scores

    def merge(self, records):

        if not records:

            return CanonicalProfile()

        records = self.sort_records(records)

        profile = CanonicalProfile()

        self.merge_scalar_fields(profile, records)

        self.merge_array_fields(profile, records)

        self.merge_experience(profile, records)

        self.merge_education(profile, records)

        self.merge_provenance(profile, records)

        self.compute_field_confidence(
            profile
        )

        self.compute_overall_confidence(
            profile
        )

        return profile

    # -----------------------------------------------------
    # Sort by source priority
    # -----------------------------------------------------

    def sort_records(self, records):

        return sorted(
            records,
            key=lambda record: SOURCE_PRIORITY.get(
                record.source,
                999
            )
        )

    # -----------------------------------------------------
    # Scalar Merge
    # -----------------------------------------------------

    def merge_scalar_fields(
        self,
        profile,
        records
    ):

        scalar_fields = [

            "full_name",

            "headline",

            "years_experience"

        ]

        for field in scalar_fields:

            value = self.first_scalar(
                records,
                field
            )

            setattr(
                profile,
                field,
                value
            )

        profile.location = self.merge_location(
            records
        )

        profile.links = self.merge_links(
            records
        )

    # -----------------------------------------------------
    # Array Merge
    # -----------------------------------------------------

    def merge_array_fields(
        self,
        profile,
        records
    ):

        profile.emails = self.merge_list(
            records,
            "emails"
        )

        profile.phones = self.merge_list(
            records,
            "phones"
        )

        profile.skills = self.merge_skills(
            records
        )

    # -----------------------------------------------------
    # Helpers
    # -----------------------------------------------------

    def first_scalar(
        self,
        records,
        field
    ):

        for record in records:

            value = getattr(
                record,
                field
            )

            if value not in (
                None,
                "",
                []
            ):

                return deepcopy(value)

        return None

    def merge_list(
        self,
        records,
        field
    ):

        merged = []

        for record in records:

            merged.extend(
                getattr(record, field)
            )

        return remove_duplicates(
            merged
        )

    def merge_location(
        self,
        records
    ):

        location = None

        for record in records:

            if location is None:

                location = deepcopy(
                    record.location
                )

                continue

            if not location.city:

                location.city = record.location.city

            if not location.region:

                location.region = record.location.region

            if not location.country:

                location.country = record.location.country

        return location

    def merge_links(
        self,
        records
    ):

        links = None

        for record in records:

            if links is None:

                links = deepcopy(
                    record.links
                )

                continue

            if not links.linkedin:

                links.linkedin = record.links.linkedin

            if not links.github:

                links.github = record.links.github

            if not links.portfolio:

                links.portfolio = record.links.portfolio

            if record.links.other:

                links.other.extend(
                    record.links.other
                )

        links.other = remove_duplicates(
            links.other
        )

        return links

    # -----------------------------------------------------
    # Remaining methods
    # -----------------------------------------------------

    def merge_skills(
        self,
        records
    ):

        merged = {}

        for record in records:

            for skill in record.skills:

                canonical = normalize_skill(skill.name)

                if not canonical:
                    continue

                key = canonical.lower()

                if key not in merged:

                    new_skill = deepcopy(skill)
                    new_skill.name = canonical

                    merged[key] = new_skill

                else:

                    existing = merged[key]

                    existing.sources.extend(skill.sources)

                    existing.sources = remove_duplicates(
                        existing.sources
                    )

                    existing.confidence = max(
                        existing.confidence,
                        skill.confidence
                    )

        return list(merged.values())

    def merge_experience(
        self,
        profile,
        records
    ):

        merged = []

        seen = set()

        for record in records:

            for exp in record.experience:

                company = canonical_company(
                    exp.company
                )

                title = canonical_title(
                    exp.title
                )

                key = (
                    (company or "").strip().lower(),
                    (title or "").strip().lower()
                )

                if key in seen:
                    continue

                seen.add(key)

                new_exp = deepcopy(exp)

                new_exp.company = company
                new_exp.title = title

                merged.append(new_exp)

        profile.experience = merged

    def merge_education(
        
        self,
        profile,
        records
    ):

        merged = []

        seen = set()

        for record in records:

            for edu in record.education:

                key = (
                    (edu.institution or "").strip().lower(),
                    (edu.degree or "").strip().lower()
                )
                
                if key in seen:

                    continue

                seen.add(key)

                merged.append(
                    deepcopy(edu)
                )

        profile.education = merged

    def merge_provenance(
        self,
        profile,
        records
    ):

        provenance = []

        for record in records:

            provenance.extend(
                deepcopy(record.provenance)
            )

        profile.provenance = provenance

    def compute_overall_confidence(
        self,
        profile
    ):

        if not profile.provenance:

            profile.overall_confidence = 0.0
            return

        scores = [
            p.confidence
            for p in profile.provenance
        ]

        base = sum(scores) / len(scores)

        # -------------------------------
        # Agreement Bonus
        # -------------------------------

        agreement_bonus = 0

        grouped = {}

        for item in profile.provenance:

            key = (
                item.field,
                self.canonical_value(
                    item.field,
                    item.value
                )
            )

            grouped.setdefault(
                key,
                set()
            ).add(item.source)

        for sources in grouped.values():

            if len(sources) >= 2:

                agreement_bonus += 0.02

            if len(sources) == 3:

                agreement_bonus += 0.03
        
        agreement_bonus = min(
            agreement_bonus,
            0.10
        )

        overall = min(
            base + agreement_bonus,
            1.0
        )

        profile.overall_confidence = round(
            overall,
            2
        )