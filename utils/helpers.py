
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_json(filename):
    file_path = DATA_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_order(order_id):
    orders = load_json("orders.json")

    for order in orders:
        if order["order_id"].upper() == order_id.upper():
            return order

    return None


def search_product(product_name):
    products = load_json("products.json")

    results = [
        product for product in products
        if product_name.lower() in product["name"].lower()
        or product_name.lower() in product["category"].lower()
    ]

    return results
