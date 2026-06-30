import re

from utils.constants import COUNTRY_MAP


def normalize_email(email):
    """
    Normalize email address.

    - Removes leading/trailing whitespace
    - Converts to lowercase
    - Returns None for invalid values
    """

    if email is None:
        return None

    email = str(email).strip().lower()

    if email == "":
        return None

    return email


def normalize_url(url):
    """
    Normalize URLs.

    - Removes leading/trailing whitespace
    - Removes trailing slash
    """

    if url is None:
        return None

    url = str(url).strip()

    if url == "":
        return None

    if url.endswith("/"):
        url = url[:-1]

    return url


def normalize_country(country):
    """
    Convert country names to ISO-3166 Alpha-2 codes.

    Example:
        India -> IN
        United States -> US

    Unknown countries are returned in uppercase.
    """

    if country is None:
        return None

    country = str(country).strip()

    if country == "":
        return None

    key = country.lower()

    return COUNTRY_MAP.get(key, country.upper())


def normalize_company(company):
    """
    Normalize company names.

    Removes extra whitespace only.
    """

    if company is None:
        return None

    company = re.sub(r"\s+", " ", str(company).strip())

    if company == "":
        return None

    return company


def normalize_title(title):
    """
    Normalize job titles.

    Removes extra whitespace only.
    No expansion is performed because we do not
    want to invent values (e.g. SW Engineer).
    """

    if title is None:
        return None

    title = re.sub(r"\s+", " ", str(title).strip())

    if title == "":
        return None

    return title


def normalize_city(city):
    """
    Normalize city names.

    Example:
        bangalore -> Bangalore
        NEW DELHI -> New Delhi
    """

    if city is None:
        return None

    city = str(city).strip()

    if city == "":
        return None

    return city.title()


def normalize_region(region):
    """
    Normalize region/state names.
    """

    if region is None:
        return None

    region = str(region).strip()

    if region == "":
        return None

    return region.title()

