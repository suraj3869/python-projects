# main.py
from scrapper import get_price
from database import save_price, get_last_price
from notifier import send_email

URL = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
TARGET_PRICE = 500  # alert when below this

def check_price():
    print("Checking price...")   # 👈 ADD THIS

    current_price = get_price(URL)
    last_price = get_last_price(URL)

    print(f"Current: {current_price}, Last: {last_price}")  # 👈 ADD THIS

    if current_price is None:
        print("Price not found, skipping...")
        return

if __name__ == "__main__":
    check_price()