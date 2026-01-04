from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Offer:
    """
    Domain model representing a single OLX offer extracted from search results.

    Attributes:
        title (str):
            Raw offer title as displayed in the listing.
        price (int):
            Offer price in PLN.
        condition (Literal["new", "used", "unknown"]):
            Normalized condition derived from listing metadata.
    """
    title: str
    price: int
    condition: Literal["new", "used", "unknown"]
