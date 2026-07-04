from dataclasses import dataclass


@dataclass(frozen=True)
class SearchCriteria:
    location_query: str = "Bellandur"
    location_suggestion_text: str = "Bellandur, Bangalore"
    bhk: str = "3 BHK"
    budget_min: int = 30000
    budget_max: int = 50000
    card_index: int = 5
