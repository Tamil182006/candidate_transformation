from datetime import datetime

from utils.constants import DATE_FORMATS


def normalize_date(date_text):
    """
    Normalize date to YYYY-MM.
    """

    if not date_text:
        return None

    date_text = date_text.strip()

    for fmt in DATE_FORMATS:

        try:

            dt = datetime.strptime(date_text, fmt)

            return dt.strftime("%Y-%m")

        except ValueError:
            pass

    return None