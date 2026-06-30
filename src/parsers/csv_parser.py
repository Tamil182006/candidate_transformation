import pandas as pd

from utils.helpers import safe_get
from models.extracted_record import ExtractedRecord
from models.field_models import Experience

from normalization.names import normalize_name
from normalization.phones import normalize_phone

from merge.provenance import add_provenance
from utils.error_handler import ErrorCollector

from utils.constants import SOURCE_CONFIDENCE
from utils.logger import logger


class CSVParser:
    """
    Parses recruiter CSV files and converts them into
    ExtractedRecord objects.
    """

    def __init__(self, file_path):
        self.file_path = file_path
        self.error_handler = ErrorCollector()

    def load_file(self):
        """
        Loads recruiter CSV.
        """

        try:
            df = pd.read_csv(self.file_path)

            logger.info(f"Loaded CSV file: {self.file_path}")

            return df

        except FileNotFoundError:

            logger.warning(f"CSV file not found: {self.file_path}")

        except pd.errors.EmptyDataError:

            logger.warning("CSV file is empty.")

        except Exception as e:

            logger.error(...)

            self.error_handler.add_error(
                source="csv",
                message="Failed parsing record",
                candidate=index,
                exception=e
            )

        return None

    def parse_row(self, row):
        """
        Converts one CSV row into an ExtractedRecord.
        """

        record = ExtractedRecord(
            source="csv",
            parser_confidence=SOURCE_CONFIDENCE["csv"]
        )

        # -------------------------------------------------
        # Name
        # -------------------------------------------------

        record.full_name = normalize_name(
            safe_get(row, "name")
        )
        
        add_provenance(
            record,
            field="full_name",
            value=record.full_name,
            source="csv",
            method="Direct Field Mapping"
        )

        # -------------------------------------------------
        # Email
        # -------------------------------------------------

        email = safe_get(row, "email")

        if email:

            record.emails.append(email)

            add_provenance(
                record,
                field="emails",
                value=email,
                source="csv",
                method="Direct Field Mapping",
                validated=True
            )

        # -------------------------------------------------
        # Phone
        # -------------------------------------------------

        phone = normalize_phone(row.get("phone"))

        if phone:

            record.phones.append(phone)

            add_provenance(
                record,
                field="phones",
                value=phone,
                source="csv",
                method="E.164 Phone Normalization",
                validated=True
            )

        # -------------------------------------------------
        # Current Experience
        # -------------------------------------------------

        company = safe_get(row, "current_company")
        title = safe_get(row, "title")
        
        if company or title:
            experience = Experience(
                company=company,
                title=title
            )

            record.experience.append(experience)

            add_provenance(
                record,
                field="experience.company",
                value=company,
                source="csv",
                method="Direct Field Mapping"
            )

            add_provenance(
                record,
                field="experience.title",
                value=title,
                source="csv",
                method="Direct Field Mapping"
            )

            # Current title becomes headline

            record.headline = title

            add_provenance(
                record,
                field="headline",
                value=title,
                source="csv",
                method="Derived From Current Experience"
            )

        return record

    def parse(self):
        """
        Parses the complete recruiter CSV.
        """

        df = self.load_file()

        if df is None:
            return []

        records = []

        for index, row in df.iterrows():

            try:

                records.append(
                    self.parse_row(row)
                )

            except Exception as e:

                logger.error(
                    f"Failed parsing row {index}: {e}"
                )

        logger.info(
            f"Parsed {len(records)} candidate(s) from CSV."
        )

        return records