from dataclasses import dataclass
from datetime import date


@dataclass
class Application:
    company: str
    role: str
    date_applied: str
    status: str = "Applied"
    id: int | None = None

    def days_since_applied(self):
        applied = date.fromisoformat(self.date_applied)
        return (date.today() - applied).days