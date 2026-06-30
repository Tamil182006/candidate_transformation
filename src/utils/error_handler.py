import json
import os
from datetime import datetime


class ErrorCollector:
    """
    Collects warnings and errors throughout the pipeline
    without stopping execution.
    """

    def __init__(self):

        self.errors = []
        self.warnings = []

    # --------------------------------------------------

    def add_error(
        self,
        source,
        message,
        candidate=None,
        field=None,
        exception=None
    ):

        self.errors.append(
            {
                "timestamp": datetime.now().isoformat(),
                "severity": "ERROR",
                "source": source,
                "candidate": candidate,
                "field": field,
                "message": message,
                "exception": str(exception) if exception else None
            }
        )

    # --------------------------------------------------

    def add_warning(
        self,
        source,
        message,
        candidate=None,
        field=None
    ):

        self.warnings.append(
            {
                "timestamp": datetime.now().isoformat(),
                "severity": "WARNING",
                "source": source,
                "candidate": candidate,
                "field": field,
                "message": message
            }
        )

    # --------------------------------------------------

    def total_errors(self):

        return len(self.errors)

    # --------------------------------------------------

    def total_warnings(self):

        return len(self.warnings)

    # --------------------------------------------------

    def has_errors(self):

        return len(self.errors) > 0

    # --------------------------------------------------

    def has_warnings(self):

        return len(self.warnings) > 0

    # --------------------------------------------------

    def summary(self):

        return {
            "errors": self.total_errors(),
            "warnings": self.total_warnings()
        }

    # --------------------------------------------------

    def export(self, filepath):

        os.makedirs(
            os.path.dirname(filepath),
            exist_ok=True
        )

        with open(
            filepath,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                {
                    "summary": self.summary(),
                    "errors": self.errors,
                    "warnings": self.warnings
                },
                file,
                indent=4
            )