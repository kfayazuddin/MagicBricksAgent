import argparse
import logging
import sys
from pathlib import Path

from magicbricks_agent.browser import launch_browser
from magicbricks_agent.config import SearchCriteria
from magicbricks_agent.output import result_writer
from magicbricks_agent.output.search_result import SearchResult
from magicbricks_agent.pages.home_page import HomePage
from magicbricks_agent.share.share_link_extractor import extract_share_link

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("magicbricks_agent")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Automate a MagicBricks rental search and extract a share link.")
    parser.add_argument("--headless", action="store_true", help="Run the browser headless (default: headed)")
    return parser.parse_args()


def run(headless: bool) -> SearchResult:
    criteria = SearchCriteria()

    with launch_browser(headless=headless) as page:
        home = HomePage(page).open().switch_to_rent()
        home.search_location(criteria.location_query, criteria.location_suggestion_text)
        home.select_property_type(criteria.bhk)
        home.set_budget_range(criteria.budget_min, criteria.budget_max)

        results = home.search()
        results.wait_for_cards(criteria.card_index)
        card = results.select_card(criteria.card_index)
        results.click_share_icon(card)

        share_link = extract_share_link(page)

    return SearchResult.create(
        location=criteria.location_suggestion_text,
        bhk=criteria.bhk,
        budget_min=criteria.budget_min,
        budget_max=criteria.budget_max,
        card_index=criteria.card_index,
        share_link=share_link,
    )


def main() -> None:
    args = parse_args()
    try:
        result = run(headless=args.headless)
    except Exception:
        log.exception("Automation failed")
        sys.exit(1)

    result_writer.write(result, Path("results"))


if __name__ == "__main__":
    main()
