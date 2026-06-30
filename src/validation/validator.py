class ValidationError(Exception):
    """
    Raised when projected output
    violates the runtime schema.
    """
    pass


class Validator:

    def __init__(self, config):

        self.config = config

    # -----------------------------------------------------

    def validate(self, output):

        if self.config.get("fields") is None:

            return True

        for field in self.config["fields"]:

            self.validate_field(
                field,
                output
            )

        return True

    # -----------------------------------------------------

    def validate_field(
        self,
        field,
        output
    ):

        path = field["path"]

        required = field.get(
            "required",
            False
        )

        expected_type = field.get(
            "type"
        )

        if required:

            if path not in output:

                raise ValidationError(
                    f"Missing required field '{path}'."
                )

            if output[path] is None:

                raise ValidationError(
                    f"Required field '{path}' is null."
                )

        if path not in output:

            return

        value = output[path]

        if value is None:

            return

        self.validate_type(
            value,
            expected_type,
            path
        )

    # -----------------------------------------------------

    def validate_type(
        self,
        value,
        expected_type,
        path
    ):

        if expected_type is None:

            return

        mapping = {

            "string": str,

            "number": (int, float),

            "boolean": bool,

            "string[]": list,

            "object": dict

        }

        python_type = mapping.get(
            expected_type
        )

        if python_type is None:

            return

        if not isinstance(
            value,
            python_type
        ):

            raise ValidationError(

                f"Field '{path}' "

                f"expected {expected_type} "

                f"but got {type(value).__name__}"

            )
