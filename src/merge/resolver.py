from copy import deepcopy

from models.canonical_profile import CanonicalProfile

from utils.constants import SOURCE_PRIORITY
from utils.helpers import (
    remove_duplicates,
    average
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

        self.compute_overall_confidence(profile)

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

                key = skill.name.lower()

                if key not in merged:

                    merged[key] = deepcopy(skill)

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

        return list(
            merged.values()
        )

        pass

    def merge_experience(
        self,
        profile,
        records
    ):

        merged = []

        seen = set()

        for record in records:

            for exp in record.experience:

                key = (
                    exp.company,
                    exp.title
                )

                if key in seen:

                    continue

                seen.add(key)

                merged.append(
                    deepcopy(exp)
                )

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
                    edu.institution,
                    edu.degree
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

        scores = [

            item.confidence

            for item in profile.provenance

        ]

        profile.overall_confidence = average(
            scores
        )