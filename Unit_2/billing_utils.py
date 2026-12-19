# Name: Bittu Kumar
# Roll Number: RU-25-10412
# Unit: Unit 2 - Python Collections, Modules & Functions
# Question Number: 2.1 - Modular Retail Inventory & Billing System (Helper Module)

import math
from datetime import datetime


def create_inventory() -> dict[str, dict]:
    """Return initial store inventory as nested dictionaries (code -> {name, price, stock, category})."""
    return {
        "P101": {"name": "Basmati Rice 5kg", "price": 620.0, "stock": 15, "category": "Groceries"},
        "P102": {"name": "Olive Oil 1L", "price": 890.0, "stock": 10, "category": "Groceries"},
        "P103": {"name": "Wireless Mouse", "price": 750.0, "stock": 12, "category": "Electronics"},
        "P104": {"name": "USB-C Hub", "price": 1450.0, "stock": 8, "category": "Electronics"},
        "P105": {"name": "Notebook Pack", "price": 240.0, "stock": 25, "category": "Stationery"},
        "P106": {"name": "Desk Lamp", "price": 1150.0, "stock": 7, "category": "Home"},
    }


def display_inventory(inventory: dict[str, dict], promo_codes: set[str]) -> None:
    """Print store inventory table."""
    print("\n-------------------- STORE INVENTORY --------------------")
    print(f"{'Code':<6} {'Item Name':<20} {'Category':<13} {'Price(Rs.)':>10} {'Stock':>7} {'Promo':>6}")
    print("-" * 67)
    for code, info in inventory.items():
        promo_flag = "YES" if code in promo_codes else "NO"
        print(
            f"{code:<6} {info['name']:<20} {info['category']:<13} "
            f"{info['price']:>10.2f} {info['stock']:>7} {promo_flag:>6}"
        )


def add_to_cart(
    inventory: dict[str, dict],
    cart: list[dict],
    code: str,
    qty: int,
) -> tuple[bool, str]:
    """Validate item code and stock, deduct inventory, and append to cart list."""
    code = code.strip().upper()
    if code not in inventory:
        return False, f"Item code '{code}' not found."
    if qty <= 0:
        return False, "Quantity must be greater than zero."

    item = inventory[code]
    if qty > item["stock"]:
        return False, f"Insufficient stock for {item['name']} (Available: {item['stock']})."

    item["stock"] -= qty
    for entry in cart:
        if entry["code"] == code:
            entry["qty"] += qty
            entry["line_total"] = entry["qty"] * entry["unit_price"]
            return True, f"Updated {item['name']} quantity to {entry['qty']}."

    cart.append(
        {
            "code": code,
            "name": item["name"],
            "category": item["category"],
            "unit_price": item["price"],
            "qty": qty,
            "line_total": item["price"] * qty,
        }
    )
    return True, f"Added {qty} x {item['name']} to cart."


def analyze_sets(cart: list[dict], promo_codes: set[str], promo_categories: set[str]) -> dict[str, set[str]]:
    """Use set operations to inspect purchased categories and compare promotional items."""
    purchased_codes = {item["code"] for item in cart}
    purchased_categories = {item["category"] for item in cart}
    return {
        "purchased_codes": purchased_codes,
        "purchased_categories": purchased_categories,
        "promo_items_bought": purchased_codes & promo_codes,
        "non_promo_items_bought": purchased_codes - promo_codes,
        "missed_promo_items": promo_codes - purchased_codes,
        "matched_promo_categories": purchased_categories & promo_categories,
        "all_seen_categories": purchased_categories | promo_categories,
    }


def calculate_totals(cart: list[dict], gst_rate: float = 0.18) -> dict[str, float]:
    """Compute subtotal, tiered discount, GST, and rounded grand total using math."""
    subtotal = sum(item["line_total"] for item in cart)

    if subtotal >= 5000:
        discount_rate = 0.15
    elif subtotal >= 2500:
        discount_rate = 0.10
    elif subtotal >= 1000:
        discount_rate = 0.05
    else:
        discount_rate = 0.0

    discount_amount = round(subtotal * discount_rate, 2)
    taxable_amount = round(subtotal - discount_amount, 2)
    gst_amount = round(taxable_amount * gst_rate, 2)
    exact_total = taxable_amount + gst_amount
    rounded_payable = float(math.ceil(exact_total))

    return {
        "subtotal": subtotal,
        "discount_rate": discount_rate * 100,
        "discount_amount": discount_amount,
        "taxable_amount": taxable_amount,
        "gst_amount": gst_amount,
        "exact_total": exact_total,
        "rounded_payable": rounded_payable,
    }


def print_invoice(cart: list[dict], totals: dict[str, float], set_report: dict[str, set[str]]) -> None:
    """Print a formatted timestamped customer invoice."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("\n===================================================================")
    print("                     RETAIL TAX INVOICE")
    print(f"Generated At: {timestamp}")
    print("===================================================================")
    print(f"{'Code':<6} {'Item Name':<20} {'Qty':>5} {'Unit(Rs.)':>12} {'Total(Rs.)':>14}")
    print("-" * 67)
    for item in cart:
        print(
            f"{item['code']:<6} {item['name']:<20} {item['qty']:>5} "
            f"{item['unit_price']:>12.2f} {item['line_total']:>14.2f}"
        )
    print("-" * 67)
    print(f"Subtotal                         : Rs. {totals['subtotal']:>10.2f}")
    print(f"Tiered Discount ({totals['discount_rate']:>4.1f}%)          : -Rs. {totals['discount_amount']:>9.2f}")
    print(f"Taxable Amount                   : Rs. {totals['taxable_amount']:>10.2f}")
    print(f"GST (18%)                        : +Rs. {totals['gst_amount']:>9.2f}")
    print(f"Net Exact Amount                 : Rs. {totals['exact_total']:>10.2f}")
    print(f"Final Payable (math.ceil)        : Rs. {totals['rounded_payable']:>10.2f}")
    print("-------------------------------------------------------------------")
    print(f"Purchased Categories (Set)       : {sorted(set_report['purchased_categories'])}")
    print(f"Promotional Items Purchased (&)  : {sorted(set_report['promo_items_bought'])}")
    print(f"Missed Promotional Items (-)     : {sorted(set_report['missed_promo_items'])}")
    print("===================================================================")
