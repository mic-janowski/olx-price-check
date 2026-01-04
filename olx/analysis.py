from typing import List, Dict
from statistics import mean, median

from olx.models import Offer


def split_by_condition(offers: List[Offer]) -> Dict[str, List[Offer]]:
    """
    Split offers into groups based on condition.

    Returns a dictionary with keys:
    - "new"
    - "used"
    - "unknown"
    """
    groups = {
        "new": [],
        "used": [],
        "unknown": [],
    }

    for offer in offers:
        groups[offer.condition].append(offer)

    return groups


def price_stats(offers: List[Offer]) -> Dict[str, float | int]:
    """
    Calculate basic price statistics for a list of offers.

    Returns:
        dict with keys:
        - count
        - min
        - max
        - mean
        - median
    """
    if not offers:
        return {
            "count": 0,
            "min": 0,
            "max": 0,
            "mean": 0,
            "median": 0,
        }

    prices = [o.price for o in offers]

    return {
        "count": len(prices),
        "min": min(prices),
        "max": max(prices),
        "mean": round(mean(prices), 2),
        "median": median(prices),
    }


def analyze_prices(offers: List[Offer]) -> Dict[str, Dict[str, float | int]]:
    """
    Perform price analysis segmented by offer condition.

    Returns a nested dictionary:
    {
        "new": {...stats...},
        "used": {...stats...},
        "unknown": {...stats...}
    }
    """
    groups = split_by_condition(offers)

    return {
        condition: price_stats(group)
        for condition, group in groups.items()
    }
