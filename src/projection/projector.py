import json

from humanfriendly.terminal import output

from validation.validator import Validator
from utils.logger import logger
from dataclasses import asdict

class Projector:
    """
    Projects the internal CanonicalProfile into a runtime-configurable output.
    """

    def __init__(self, config_path=None):

        self.config = self.load_config(config_path)

    # ---------------------------------------------------------

    def load_config(self, config_path):

        if config_path is None:

            return {
                "fields": None,
                "include_confidence": True,
                "include_provenance": True,
                "on_missing": "null"
            }

        try:

            with open(config_path, "r", encoding="utf-8") as file:

                config = json.load(file)

            logger.info(f"Loaded projection config: {config_path}")

            return config

        except Exception as e:

            logger.error(f"Failed loading config: {e}")

            raise

    # ---------------------------------------------------------

    def project(self, profile):

        if self.config["fields"] is None:

            output = self.project_default(profile)

        else:

            output = self.project_custom(profile)

        Validator(self.config).validate(output)

        return output



    def project_default(self, profile):

        output = profile.to_dict()

        if not self.config.get("include_confidence", True):

            output.pop("overall_confidence", None)

            output.pop("field_confidence", None)

        if not self.config.get("include_provenance", True):

            output.pop("provenance", None)

        return output

    # ---------------------------------------------------------

    def project_custom(self, profile):

        output = {}

        for field in self.config["fields"]:

            source = field.get(
                "from",
                field["path"]
            )

            value = self.extract_value(
                profile,
                source
            )

            value = self.apply_missing_policy(
                value
            )

            if value == "__OMIT__":

                continue

            output[field["path"]] = self.normalize_value(
                    value,
                    field
                )

        if self.config.get(
            "include_confidence",
            True
        ):

            output["overall_confidence"] = (
                profile.overall_confidence
            )

        if self.config.get(
            "include_provenance",
            False
        ):

            output["provenance"] = (
                profile.provenance
            )

        return output


    def apply_missing_policy(
        self,
        value
    ):

        if value not in (
            None,
            "",
            []
        ):

            return value

        policy = self.config.get(
            "on_missing",
            "null"
        )

        if policy == "null":

            return None

        if policy == "omit":

            return "__OMIT__"

        if policy == "error":

            raise ValueError(
                "Required value missing."
            )

        return None

    def extract_value(
        self,
        profile,
        path
    ):

        data = asdict(profile)

        try:

            # -----------------------------
            # skills[].name
            # -----------------------------

            if "[]" in path:

                field, child = path.split("[].")

                items = data.get(field, [])

                result = []

                for item in items:

                    if isinstance(item, dict):

                        result.append(
                            item.get(child)
                        )

                return result

            # -----------------------------
            # emails[0]
            # phones[0]
            # -----------------------------

            if "[" in path and "]" in path:

                field = path[:path.index("[")]

                index = int(
                    path[
                        path.index("[") + 1:
                        path.index("]")
                    ]
                )

                values = data.get(field, [])

                if index < len(values):

                    return values[index]

                return None

            # -----------------------------
            # location.city
            # links.github
            # -----------------------------

            if "." in path:

                current = data

                for part in path.split("."):

                    if isinstance(current, dict):

                        current = current.get(part)

                    else:

                        return None

                return current

            # -----------------------------
            # simple field
            # -----------------------------

            return data.get(path)

        except Exception:

            return None

    def normalize_value(
        self,
        value,
        field
    ):

        if value is None:

            return None

        normalization = field.get(
            "normalize"
        )

        if normalization is None:

            return value


        return value