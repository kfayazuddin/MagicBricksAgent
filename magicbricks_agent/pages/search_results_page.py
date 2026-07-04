import time

from playwright.sync_api import Locator, Page

CARD_SELECTOR = ".mb-srp__card"
SHARE_ICON_SELECTOR = ".mb-srp__card__share--icon"


class SearchResultsPage:
    def __init__(self, page: Page):
        self.page = page

    def wait_for_cards(self, minimum_count: int, timeout_ms: int = 20000) -> None:
        deadline = time.monotonic() + (timeout_ms / 1000)
        while time.monotonic() < deadline:
            if self.page.locator(CARD_SELECTOR).count() >= minimum_count:
                return
            self.page.wait_for_timeout(500)
        raise RuntimeError(
            f"Timed out waiting for at least {minimum_count} result cards "
            f"(found {self.page.locator(CARD_SELECTOR).count()})"
        )

    def select_card(self, one_based_index: int) -> Locator:
        card = self.page.locator(CARD_SELECTOR).nth(one_based_index - 1)
        card.scroll_into_view_if_needed()
        self.page.wait_for_timeout(500)
        return card

    def click_share_icon(self, card: Locator) -> None:
        share_icon = card.locator(SHARE_ICON_SELECTOR).first
        share_icon.wait_for(state="visible", timeout=5000)
        share_icon.click(timeout=5000)
        self.page.wait_for_timeout(1000)
