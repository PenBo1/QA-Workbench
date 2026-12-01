"""Fictional teaching adapter. All amounts use integer minor currency units."""


class PlanAccount:
    def __init__(self):
        self._plan = "A"
        self._credits = {}

    def upgrade(self, remaining_minutes):
        """This demo accepts positive whole minutes only. Expiry is out of scope."""
        if type(remaining_minutes) is not int or remaining_minutes <= 0:
            raise ValueError("expected positive whole minutes")
        days = (remaining_minutes + 1439) // 1440
        order_id = len(self._credits) + 1
        self._credits[order_id] = days * 1200
        self._plan = "B"
        return order_id

    def current_plan(self):
        return self._plan

    def final_credit(self, order_id):
        if order_id not in self._credits:
            raise KeyError(f"Unknown order: {order_id}")
        return self._credits[order_id]

    def order_count(self):
        return len(self._credits)
