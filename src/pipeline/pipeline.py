from parsers.csv_parser import CSVParser
from parsers.ats_parser import ATSParser
from parsers.notes_parser import NotesParser
from utils.error_handler import ErrorCollector
from merge.resolver import Resolver

from utils.logger import logger


class CandidatePipeline:
    """
    End-to-end pipeline for building canonical
    candidate profiles from multiple sources.
    """

    def __init__(
        self,
        csv_path,
        ats_path,
        notes_path
    ):

        self.csv_path = csv_path
        self.ats_path = ats_path
        self.notes_path = notes_path
        self.error_handler = ErrorCollector()
        self.resolver = Resolver()

    # -----------------------------------------------------

    def load_sources(self):

        csv_records = CSVParser(
            self.csv_path
        ).parse()

        ats_records = ATSParser(
            self.ats_path
        ).parse()

        notes_records = NotesParser(
            self.notes_path
        ).parse()

        return (
            csv_records,
            ats_records,
            notes_records
        )

    # -----------------------------------------------------

    def merge_records(
        self,
        csv_records,
        ats_records,
        notes_records
    ):

        profiles = []

        total = max(
            len(csv_records),
            len(ats_records),
            len(notes_records)
        )

        for i in range(total):

            records = []

            if i < len(csv_records):
                records.append(csv_records[i])

            if i < len(ats_records):
                records.append(ats_records[i])

            if i < len(notes_records):
                records.append(notes_records[i])

            profile = self.resolver.merge(records)

            profiles.append(profile)

        return profiles

    # -----------------------------------------------------

    def run(self):

        logger.info(
            "Starting Candidate Transformation Pipeline..."
        )

        (
            csv_records,
            ats_records,
            notes_records
        ) = self.load_sources()

        profiles = self.merge_records(
            csv_records,
            ats_records,
            notes_records
        )

        logger.info(
            f"Successfully generated {len(profiles)} canonical profiles."
        )

        return profiles