import re

from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from magicbricks_agent.pages.search_results_page import SearchResultsPage

HOME_URL = "https://www.magicbricks.com/"

BHK_CHECKBOX_IDS = {
    "1 BHK": "bhkFlatHouse_0",
    "2 BHK": "bhkFlatHouse_1",
    "3 BHK": "bhkFlatHouse_2",
    "4 BHK": "bhkFlatHouse_3",
    "5 BHK": "bhkFlatHouse_4",
}

INTERSTITIAL_DISMISS_SELECTORS = [
    "button:has-text('Not Now')",
    ".mb-modal__close",
    "[aria-label='Close']",
]


class HomePage:
    def __init__(self, page: Page):
        self.page = page

    def open(self) -> "HomePage":
        self.page.goto(HOME_URL, wait_until="domcontentloaded")
        self.page.wait_for_timeout(1500)
        self._dismiss_interstitial_if_present()
        return self

    def _dismiss_interstitial_if_present(self) -> None:
        for selector in INTERSTITIAL_DISMISS_SELECTORS:
            try:
                self.page.locator(selector).first.click(timeout=1500)
                self.page.wait_for_timeout(300)
            except PlaywrightTimeoutError:
                continue

    def switch_to_rent(self) -> "HomePage":
        self.page.click("#tabRENT", timeout=5000)
        self.page.wait_for_timeout(1000)
        return self

    def search_location(self, location_query: str, exact_suggestion_text: str) -> "HomePage":
        self.page.click("#keyword_autoSuggestSelectedDiv", timeout=5000)
        self.page.fill("#keyword", "")
        self.page.type("#keyword", location_query, delay=80)
        self.page.click(f"text={exact_suggestion_text}", timeout=5000)
        self.page.wait_for_timeout(500)
        return self

    def select_property_type(self, bhk: str) -> "HomePage":
        if bhk not in BHK_CHECKBOX_IDS:
            raise ValueError(f"Unsupported BHK value: {bhk!r}")

        self.page.click("#buy_proertyTypeDefault", timeout=5000)
        self.page.locator("label[for='bhkFlatHouse_0']").wait_for(state="visible", timeout=5000)

        target_id = BHK_CHECKBOX_IDS[bhk]
        for checkbox_id in BHK_CHECKBOX_IDS.values():
            checkbox = self.page.locator(f"#{checkbox_id}")
            should_be_checked = checkbox_id == target_id
            if checkbox.is_checked() != should_be_checked:
                self.page.click(f"label[for='{checkbox_id}']")
                self.page.wait_for_timeout(200)

        self.page.click("body", position={"x": 50, "y": 500})
        self.page.wait_for_timeout(500)
        return self

    def set_budget_range(self, budget_min: int, budget_max: int) -> "HomePage":
        self.page.click("#rent_budget_lbl", timeout=5000)
        self.page.locator("#minBudjet").wait_for(state="visible", timeout=5000)

        min_item = self.page.locator("#minBudjet .mb-search__min-max__item").filter(
            has_text=re.compile(rf"^₹{budget_min}$")
        )
        min_item.click(timeout=5000)
        self.page.wait_for_timeout(400)

        self.page.click("#budgetMax")
        self.page.locator("#maxBudjet").wait_for(state="visible", timeout=5000)
        max_item = self.page.locator("#maxBudjet .mb-search__min-max__item").filter(
            has_text=re.compile(rf"^₹{budget_max}$")
        )
        max_item.click(timeout=5000)
        self.page.wait_for_timeout(400)

        self.page.click("body", position={"x": 50, "y": 500})
        self.page.wait_for_timeout(400)

        label_text = self.page.locator("#rent_budget_lbl").inner_text()
        expected = f"{budget_min} - {budget_max}"
        if expected not in label_text:
            raise RuntimeError(f"Budget range not applied correctly: expected '{expected}', got '{label_text}'")
        return self

    def search(self) -> SearchResultsPage:
        with self.page.expect_navigation(wait_until="domcontentloaded", timeout=30000):
            self.page.click(".mb-search__btn")
        self.page.wait_for_timeout(2000)
        return SearchResultsPage(self.page)
