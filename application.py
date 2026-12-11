from dataclasses import dataclass


@dataclass
class Application:
    company: str
    role: str
    date_applied: str
    status: str = "Applied"
    id: int | None = None