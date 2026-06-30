from utils.helpers import safe_strip


def normalize_name(name):
    """
    Normalize candidate names.

    Example:
        john smith
        JOHN SMITH
        john    smith

    ->
        John Smith
    """

    if not name:
        return None

    name = safe_strip(name)

    if not name:
        return None

    words = name.split()

    normalized = []

    for word in words:
        normalized.append(word.capitalize())

    return " ".join(normalized)