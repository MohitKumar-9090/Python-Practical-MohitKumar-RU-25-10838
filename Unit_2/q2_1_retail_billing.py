# Name: Mohit Kumar | Roll Number: RU-25-10838 | Unit: 2 | Question Number: 2.1
"""Modular retail inventory and billing system."""

import math
from datetime import datetime

from billing_utils import checkout_totals, money, valid_quantity


INVENTORY = {
    "P101": {"name": "Wireless Mouse", "category": "Electronics", "price": 799.0, "stock": 12},
    "P102": {"name": "USB Keyboard", "category": "Electronics", "price": 1199.0, "stock": 8},
    "P103": {"name": "Python Notebook", "category": "Stationery", "price": 249.0, "stock": 30},
    "P104": {"name": "Steel Bottle", "category": "Home", "price": 549.0, "stock": 15},
    "P105": {"name": "Data Science Book", "category": "Books", "price": 899.0, "stock": 10},
}
PROMOTIONAL_CATEGORIES = {"Electronics", "Stationery", "Books"}


def show_inventory() -> None:
    """Display the nested-dictionary inventory."""
    print("\nAvailable inventory")
    print("-" * 70)
    print(f"{'Code':<7}{'Item':<22}{'Category':<15}{'Price':>12}{'Stock':>10}")
    for code, item in INVENTORY.items():
        print(
            f"{code:<7}{item['name']:<22}{item['category']:<15}"
            f"{money(float(item['price'])):>12}{int(item['stock']):>10}"
        )


def add_to_cart(cart: list[dict[str, object]]) -> None:
    """Prompt for an inventory code and quantity, then add a cart line."""
    entry = input("Enter product code and quantity (or DONE): ").strip()
    if entry.upper() == "DONE":
        return

    parts = entry.upper().split()
    if len(parts) != 2:
        print("Use the format: product_code quantity")
        return
    code, quantity_text = parts
    if code not in INVENTORY:
        print("Unknown product code.")
        return
    try:
        quantity = valid_quantity(quantity_text)
    except ValueError as error:
        print(f"Invalid quantity: {error}")
        return

    item = INVENTORY[code]
    if quantity > int(item["stock"]):
        print(f"Only {item['stock']} units are in stock.")
        return

    item["stock"] = int(item["stock"]) - quantity
    line_total = float(item["price"]) * quantity
    cart.append(
        {
            "code": code,
            "name": item["name"],
            "category": item["category"],
            "quantity": quantity,
            "unit_price": item["price"],
            "line_total": line_total,
        }
    )
    print(f"Added {quantity} x {item['name']} ({money(line_total)}).")


def print_invoice(cart: list[dict[str, object]]) -> None:
    """Print a timestamped invoice using helper-module calculations."""
    if not cart:
        print("Cart is empty; no invoice generated.")
        return

    totals = checkout_totals(cart)
    purchased_categories = {str(item["category"]) for item in cart}
    eligible_categories = purchased_categories & PROMOTIONAL_CATEGORIES
    non_promotional_categories = purchased_categories - PROMOTIONAL_CATEGORIES
    total_units = sum(int(item["quantity"]) for item in cart)
    packages = math.ceil(total_units / 3)

    print("\n" + "=" * 72)
    print("                         RETAIL INVOICE")
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 72)
    print(f"{'Item':<24}{'Qty':>5}{'Unit Price':>16}{'Line Total':>17}")
    for item in cart:
        print(
            f"{str(item['name']):<24}{int(item['quantity']):>5}"
            f"{money(float(item['unit_price'])):>16}{money(float(item['line_total'])):>17}"
        )
    print("-" * 72)
    print(f"Subtotal: {money(totals['subtotal'])}")
    print(
        f"Tiered discount ({totals['discount_rate']:.0%}): "
        f"-{money(totals['discount'])}"
    )
    print(f"GST (18%): {money(totals['gst'])}")
    print(f"GRAND TOTAL: {money(totals['grand_total'])}")
    print(f"Unique purchased categories: {', '.join(sorted(purchased_categories))}")
    print(f"Promotional-category intersection: {', '.join(sorted(eligible_categories)) or 'None'}")
    print(f"Non-promotional categories: {', '.join(sorted(non_promotional_categories)) or 'None'}")
    print(f"Packing estimate: {packages} package(s) for {total_units} unit(s).")
    print("=" * 72)


def main() -> None:
    """Run the retail-billing driver."""
    cart: list[dict[str, object]] = []
    print("Welcome to the Modular Retail Billing System.")
    while True:
        show_inventory()
        add_to_cart(cart)
        if input("Add another item? (y/n): ").strip().lower() != "y":
            break
    print_invoice(cart)


if __name__ == "__main__":
    main()
