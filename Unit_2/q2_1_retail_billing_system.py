# Name: Bittu Kumar
# Roll Number: RU-25-10412
# Unit: Unit 2 - Python Collections, Modules & Functions
# Question Number: 2.1 - Modular Retail Inventory & Billing System

import math
from datetime import datetime
import billing_utils


def main() -> None:
    print("==================================================")
    print("   UNIT 2.1: RETAIL INVENTORY & BILLING SYSTEM")
    print(f"   Session Started: {datetime.now().strftime('%d-%b-%Y %H:%M:%S')}")
    print("==================================================")

    inventory = billing_utils.create_inventory()
    promo_codes = {"P102", "P104", "P106"}
    promo_categories = {"Electronics", "Home"}
    cart: list[dict] = []

    while True:
        print("\n1. View Inventory")
        print("2. Add Item to Cart")
        print("3. View Current Cart")
        print("4. Generate Timestamped Invoice & Checkout")
        print("5. Exit")

        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            billing_utils.display_inventory(inventory, promo_codes)

        elif choice == "2":
            billing_utils.display_inventory(inventory, promo_codes)
            code = input("Enter product code (e.g., P101): ").strip()
            qty_raw = input("Enter quantity: ").strip()
            try:
                qty = int(qty_raw)
            except ValueError:
                print("Error: Quantity must be an integer.")
                continue
            ok, msg = billing_utils.add_to_cart(inventory, cart, code, qty)
            print(msg)

        elif choice == "3":
            if not cart:
                print("Cart is currently empty.")
            else:
                print("\n--- Current Cart ---")
                for idx, entry in enumerate(cart, start=1):
                    print(f"{idx}. {entry['name']} ({entry['code']}) x {entry['qty']} = Rs. {entry['line_total']:.2f}")
                est = math.fsum(entry["line_total"] for entry in cart)
                print(f"Running Cart Subtotal: Rs. {est:.2f}")

        elif choice == "4":
            if not cart:
                print("Cart is empty! Add items before checkout.")
                continue
            totals = billing_utils.calculate_totals(cart)
            set_report = billing_utils.analyze_sets(cart, promo_codes, promo_categories)
            billing_utils.print_invoice(cart, totals, set_report)
            break

        elif choice == "5":
            print("Exiting Retail Billing System. Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()
