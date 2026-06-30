import phonenumbers


def normalize_phone(phone, region="IN"):
    """
    Convert phone numbers to E.164 format.

    Returns None if invalid.
    """

    if not phone:
        return None

    try:

        parsed = phonenumbers.parse(phone, region)

        if not phonenumbers.is_valid_number(parsed):
            return None

        return phonenumbers.format_number(
            parsed,
            phonenumbers.PhoneNumberFormat.E164
        )

    except Exception:
        return None