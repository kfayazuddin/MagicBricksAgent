from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

LINK_VALUE_SELECTOR = ".mb-srp__share-prop__flex-row--value"


class ShareLinkNotFoundError(RuntimeError):
    pass


def extract_share_link(page: Page) -> str:
    locator = page.locator(LINK_VALUE_SELECTOR).first
    try:
        locator.wait_for(state="visible", timeout=5000)
    except PlaywrightTimeoutError as exc:
        raise ShareLinkNotFoundError("Share link element did not appear in the share modal") from exc

    link = locator.inner_text().strip()
    if not link:
        raise ShareLinkNotFoundError("Share modal appeared but the link text was empty")
    return link
