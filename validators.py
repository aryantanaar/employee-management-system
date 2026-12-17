"""
validators.py
Small functions that check whether the user typed something sensible.
Each function returns True if the value is fine, otherwise False.
"""

import re


def is_valid_id(value):
    # 2 to 10 letters/digits, e.g. E101 or 1001
    return re.fullmatch(r"[A-Za-z0-9]{2,10}", value) is not None


def is_valid_name(value):
    # only letters, spaces, dot, apostrophe and hyphen
    return re.fullmatch(r"[A-Za-z][A-Za-z .'-]{1,49}", value) is not None


def is_valid_text(value):
    # used for department and designation, e.g. "Human Resources", "Sr. Developer"
    return re.fullmatch(r"[A-Za-z][A-Za-z .&/-]{1,29}", value) is not None


def is_valid_email(value):
    return re.fullmatch(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", value) is not None


def is_valid_salary(value):
    try:
        number = float(value)
    except (ValueError, TypeError):
        return False
    return 0 < number < 100000000


def is_valid_bonus(value):
    try:
        number = float(value)
    except (ValueError, TypeError):
        return False
    return 0 <= number < 100000000


def is_valid_duration(value):
    # internship length in months (1 to 24)
    try:
        number = int(value)
    except (ValueError, TypeError):
        return False
    return 1 <= number <= 24
