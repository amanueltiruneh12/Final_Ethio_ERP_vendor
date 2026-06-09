from dataclasses import dataclass


@dataclass
class ListPartiesQuery:
    search: str | None = None
    is_active: bool | None = None
    page: int = 1
    per_page: int = 20