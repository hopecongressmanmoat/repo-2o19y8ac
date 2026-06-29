"""Input validation utilities."""

import re


def is_valid_email(email):
    """Return True if the string is a valid email address (basic check)."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url):
    """Return True if the string is a valid URL (basic check)."""
    pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    return bool(re.match(pattern, url))


def is_valid_ipv4(ip):
    """Return True if the string is a valid IPv4 address."""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if part != str(num):  # no leading zeros
            return False
    return True


def is_strong_password(password):
    """Return True if the password meets strength requirements.

    Requirements: at least 8 characters, one uppercase, one lowercase,
    one digit, and one special character.
    """
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_phone(phone):
    """Return True if the string matches a common phone pattern.

    Accepts formats like: +1-555-555-5555, (555) 555-5555, 555-555-5555, 5555555555
    """
    pattern = r"^(\+\d{1,3}[- ]?)?(\(\d{3}\)|\d{3})[- ]?\d{3}[- ]?\d{4}$"
    return bool(re.match(pattern, phone))


def is_valid_date(date_str, fmt="YYYY-MM-DD"):
    """Return True if the date string matches the expected format and is valid."""
    if fmt == "YYYY-MM-DD":
        pattern = r"^\d{4}-\d{2}-\d{2}$"
        if not re.match(pattern, date_str):
            return False
        parts = date_str.split("-")
        year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
        if month < 1 or month > 12:
            return False
        days_in_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
            days_in_month[2] = 29
        if day < 1 or day > days_in_month[month]:
            return False
        return True
    return False


def is_valid_credit_card(number):
    """Validate a credit card number using the Luhn algorithm."""
    digits = number.replace(" ", "").replace("-", "")
    if not digits.isdigit() or len(digits) < 13 or len(digits) > 19:
        return False
    total = 0
    reverse_digits = digits[::-1]
    for i, d in enumerate(reverse_digits):
        n = int(d)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


def sanitize_input(text):
    """Sanitize user input by stripping HTML tags and trimming whitespace."""
    cleaned = re.sub(r"<[^>]+>", "", text)
    return cleaned.strip()
