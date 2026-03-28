def get_price(url):
    import requests
    from bs4 import BeautifulSoup
    import re

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    element = soup.select_one(".price_color")

    if element is None:
        print("Price not found")
        return None

    price = element.text.strip()
    price = re.sub(r"[^\d.]", "", price)
    price = float(price)

    return price