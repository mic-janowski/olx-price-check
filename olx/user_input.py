def get_user_input() -> tuple[str, int, int]:
    """
    Prompt the user for search parameters.

    Expected input format:
        set_number, price_min, price_max

    Example:
        10260, 500, 2000

    Returns:
        tuple[str, int, int]:
            (set_number, price_min, price_max)
    """
    while True:
        raw = input(
            "Podaj: numer_zestawu, cena_min, cena_max (np. 10260, 500, 2000): "
        )

        try:
            set_number, price_min, price_max = [
                value.strip() for value in raw.split(",")
            ]

            return set_number, int(price_min), int(price_max)

        except ValueError:
            print("❌ Błędny format. Spróbuj ponownie.")