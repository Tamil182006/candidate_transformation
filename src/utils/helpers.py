from typing import List
import pandas as pd


def safe_get(data, key):
    """
    Safely retrieves a value from a pandas Series or dictionary.

    Returns:
        None -> missing / NaN / empty
        stripped string -> otherwise
    """

    value = data.get(key)

    if pd.isna(value):
        return None

    value = str(value).strip()

    if value == "":
        return None

    return value


def remove_duplicates(values: List[str]) -> List[str]:
    """
    Removes duplicates while preserving order.
    """

    seen = set()
    result = []

    for value in values:

        if value is None:
            continue

        value = value.strip()

        if value == "":
            continue

        if value not in seen:
            seen.add(value)
            result.append(value)

    return result


def first_non_empty(*values):
    """
    Returns the first non-empty value.
    """

    for value in values:

        if value is None:
            continue

        if isinstance(value, str):

            value = value.strip()

            if value:
                return value

        else:
            return value

    return None


def average(numbers):

    if not numbers:
        return 0.0

    return round(sum(numbers) / len(numbers), 2)


def safe_lower(text):

    if text is None:
        return ""

    return text.strip().lower()


def safe_strip(text):

    if text is None:
        return None

    text = text.strip()

    return text if text else None


def flatten(list_of_lists):

    result = []

    for item in list_of_lists:

        result.extend(item)

    return result