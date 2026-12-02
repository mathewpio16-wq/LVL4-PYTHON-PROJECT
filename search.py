"""Linear search by case ID."""
from database import get_all_cases


def search_case(cases, case_id):
    for case in cases:
        if case["case_id"] == case_id:
            return case
    return None


def search_case_from_db(case_id, actor):
    try:
        case_id = int(case_id)
    except (ValueError, TypeError):
        return None
    return search_case(get_all_cases(actor), case_id)


def search_title_from_db(title, actor):
    """Linear search for every visible case containing the supplied title."""
    term = title.strip().casefold()
    if not term:
        return []
    return [case for case in get_all_cases(actor) if term in case["case_title"].casefold()]
