from olx.models import Offer


def is_correct_set(offer: Offer, set_number: str) -> bool:
    """
    Check whether the offer refers to the target LEGO set number.
    """
    return set_number in offer.title


def is_not_packaging_only(offer: Offer) -> bool:
    """
    Exclude offers that sell only packaging or accessories.
    """
    title = offer.title.lower()

    banned_keywords = [
        "karton",
        "pudełko",
        "pudelko",
        "opakowanie",
        "instrukcja",
        "box",
    ]

    return not any(keyword in title for keyword in banned_keywords)


def is_price_reasonable(
    offer: Offer,
    price_min: int,
    price_max: int,
) -> bool:
    """
    Filter out obvious price outliers.
    """
    return price_min <= offer.price <= price_max


def is_valid_offer(
    offer: Offer,
    set_number: str,
    price_min: int,
    price_max: int,
) -> bool:
    """
    Aggregate domain-level validation for an offer.
    """
    return (
        is_correct_set(offer, set_number)
        and is_not_packaging_only(offer)
        and is_price_reasonable(offer, price_min, price_max)
    )
