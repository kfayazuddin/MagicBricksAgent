from dataclasses import asdict, dataclass
from datetime import datetime, timezone


@dataclass
class SearchResult:
    location: str
    bhk: str
    budget_min: int
    budget_max: int
    card_index: int
    share_link: str
    timestamp: str

    @classmethod
    def create(
        cls,
        location: str,
        bhk: str,
        budget_min: int,
        budget_max: int,
        card_index: int,
        share_link: str,
    ) -> "SearchResult":
        return cls(
            location=location,
            bhk=bhk,
            budget_min=budget_min,
            budget_max=budget_max,
            card_index=card_index,
            share_link=share_link,
            timestamp=datetime.now(timezone.utc).isoformat(),
        )

    def to_dict(self) -> dict:
        return asdict(self)
