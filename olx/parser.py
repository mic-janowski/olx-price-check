from typing import List
import re

from bs4 import BeautifulSoup

from olx.models import Offer


def parse_offers(html: str) -> List[Offer]:
    """
    Parse OLX search results HTML and extract offer data.

    The parser is intentionally context-agnostic:
    it does not know which LEGO set is being analyzed
    and does not apply any business rules or filtering.

    Args:
        html (str):
            Raw HTML content of an OLX search results page.

    Returns:
        List[Offer]:
            List of parsed Offer objects containing:
            - title
            - price
            - condition
    """
    soup = BeautifulSoup(html, "lxml")
    offers: List[Offer] = []

    # Each listing card represents a single offer
    cards = soup.find_all("div", class_="css-1apmciz")

    for card in cards:
        # --- TITLE ---
        title_tag = card.find("h4", class_="css-hzlye5")
        if not title_tag:
            continue

        title = title_tag.get_text(strip=True)

        # --- PRICE ---
        price_tag = card.find("p", attrs={"data-testid": "ad-price"})
        if not price_tag:
            continue

        price_text = price_tag.get_text(strip=True)
        price_digits = re.sub(r"[^\d]", "", price_text)
        if not price_digits:
            continue

        price = int(price_digits)

        # --- CONDITION ---
        condition = "unknown"
        condition_tag = card.find("span", title=True)
        if condition_tag:
            condition_text = condition_tag.get("title", "").lower()
            if "nowe" in condition_text:
                condition = "new"
            elif "używane" in condition_text or "uzywane" in condition_text:
                condition = "used"

        offers.append(
            Offer(
                title=title,
                price=price,
                condition=condition,
            )
        )

    return offers
