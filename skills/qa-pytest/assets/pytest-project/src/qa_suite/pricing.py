"""Fictional contract used by the local service and unit tests."""


def old_plan_credit(minutes: int) -> int:
    """Return credit in minor units for 1..10080 whole remaining minutes."""
    if type(minutes) is not int or not 1 <= minutes <= 10080:
        raise ValueError("invalid_minutes")
    days = (minutes + 1439) // 1440
    return days * 1200
