import requests


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}


def fetch_search_page(query: str) -> str:
    """
    Pobiera surowy HTML strony wyników OLX dla podanego hasła.

    Args:
        query: fraza wyszukiwania, np. "zestaw lego 10260"

    Returns:
        HTML strony jako string
    """
    formatted_query = query.replace(" ", "-")
    url = f"https://www.olx.pl/oferty/q-{formatted_query}/"

    response = requests.get(
        url,
        headers=HEADERS,
        timeout=10,
    )
    response.raise_for_status()

    return response.text
