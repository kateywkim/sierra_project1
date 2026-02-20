from datetime import datetime


# Accepted date formats
DATE_FORMATS = [
    "%Y-%m-%d",   # 2024-06-30
    "%m/%d/%Y",   # 06/30/2024
    "%m/%d/%y",   # 06/30/24
]

#list of functions for parsing and normalizing expense records, including date and amount validation.

def parse_date(raw):
    """
    Validates and normalizes date.
    Returns YYYY-MM-DD string or None if invalid.
    """
    if raw is None:
        return None

    s = str(raw).strip()
    if s == "":
        return None

    for fmt in DATE_FORMATS:
        try:
            dt = datetime.strptime(s, fmt)
            return dt.strftime("%Y-%m-%d")
        except ValueError:
            continue

    return None


def parse_amount(raw):
    """
    Validate and convert amount to float.
    Returns float or None if invalid.
    """
    if raw is None:
        return None

    # Already numeric
    if isinstance(raw, (int, float)):
        return float(raw)

    s = str(raw).strip()
    if s == "":
        return None

    try:
        return float(s)
    except ValueError:
        return None


def normalize_expense(expense_dict, warnings=None, index=None):
    """
    Cleans and validates one expense record.

    Returns cleaned dict OR None if record should be skipped.
    """
    if warnings is None:
        warnings = []

    if not isinstance(expense_dict, dict):
        warnings.append(f"Record {index}: not a dictionary -> skipped")
        return None

    date = parse_date(expense_dict.get("date"))
    amount = parse_amount(expense_dict.get("amount"))

    category = expense_dict.get("category")
    category = "" if category is None else str(category).strip()
    if category == "":
        category = "Uncategorized"

    description = expense_dict.get("description")
    description = "" if description is None else str(description).strip()
    if description == "":
        description = "(no description)"

    # Required fields
    if date is None:
        warnings.append(
            f"Record {index}: invalid/missing date '{expense_dict.get('date')}' -> skipped"
        )
        return None

    if amount is None:
        warnings.append(
            f"Record {index}: invalid/missing amount '{expense_dict.get('amount')}' -> skipped"
        )
        return None

    return {
        "date": date,
        "amount": amount,
        "category": category,
        "description": description
    }
