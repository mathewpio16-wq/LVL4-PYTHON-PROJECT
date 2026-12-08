"""Linear search by case ID."""
from database import get_all_cases


def search_case(cases, case_id):
    # Scan records in order and stop at the first matching ID.
    for case in cases:
        if case["case_id"] == case_id:
            return case
    return None


def search_case_from_db(case_id, actor):
    try:
        case_id = int(case_id)
    except (ValueError, TypeError):
        return None
    # Fetch only the records visible to the authenticated actor.
    return search_case(get_all_cases(actor), case_id)


def search_title_from_db(title, actor):
    """Linear search for every visible case containing the supplied title."""
    # Normalise the query for case-insensitive partial matching.
    term = title.strip().casefold()
    if not term:
        return []
    return [case for case in get_all_cases(
        actor) if term in case["case_title"].casefold()]
