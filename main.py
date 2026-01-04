from olx.user_input import get_user_input
from olx.client import fetch_search_page
from olx.parser import parse_offers
from olx.filters import is_valid_offer
from olx.analysis import analyze_prices


def print_price_report(
    set_number: str,
    price_min: int,
    price_max: int,
    analysis: dict,
) -> None:
    """
    Print a human-readable market price report based on analysis results.
    """
    print("\n=== RAPORT RYNKOWY ===")
    print(f"Zestaw LEGO: {set_number}")
    print(f"Widełki użytkownika: {price_min} – {price_max} zł\n")

    for condition, stats in analysis.items():
        if stats["count"] == 0:
            continue

        print(f"[{condition.upper()}]")
        print(f"Liczba ofert: {stats['count']}")
        print(f"Zakres cen: {stats['min']} – {stats['max']} zł")
        print(f"Średnia: {stats['mean']} zł")
        print(f"Mediana: {stats['median']} zł")

        median = stats["median"]
        if price_min <= median <= price_max:
            print("→ Mediana mieści się w Twoich widełkach")
        elif median < price_min:
            print("→ Rynek jest poniżej Twoich widełek (szukasz drożej niż trzeba)")
        else:
            print("→ Rynek jest powyżej Twoich widełek (szukasz okazji)")

        print()


def main() -> None:
    # --- INPUT ---
    set_number, price_min, price_max = get_user_input()

    # --- FETCH ---
    query = f"Lego {set_number}"
    html = fetch_search_page(query)

    # --- PARSE ---
    offers = parse_offers(html)

    # --- FILTER ---
    valid_offers = [
        o for o in offers
        if is_valid_offer(o, set_number, price_min, price_max)
    ]

    invalid_offers = [
        o for o in offers
        if not is_valid_offer(o, set_number, price_min, price_max)
    ]

    # --- BASIC SUMMARY ---
    print(f"\nWszystkie oferty: {len(offers)}")
    print(f"Poprawne oferty: {len(valid_offers)}")
    print(f"Odrzucone oferty: {len(invalid_offers)}")

    # --- ANALYSIS ---
    analysis_result = analyze_prices(valid_offers)

    # --- REPORT ---
    print_price_report(
        set_number=set_number,
        price_min=price_min,
        price_max=price_max,
        analysis=analysis_result,
    )


if __name__ == "__main__":
    main()
