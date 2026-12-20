# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 2
# Question: 2.1

import math
from datetime import datetime

import billing_utils

inventory = {
    "P01": {"name": "Rice 5kg", "price": 420.0, "stock": 20, "category": "Grocery"},
    "P02": {"name": "Notebook", "price": 60.0, "stock": 100, "category": "Stationery"},
    "P03": {"name": "Headphones", "price": 1499.0, "stock": 10, "category": "Electronics"},
    "P04": {"name": "T-Shirt", "price": 499.0, "stock": 25, "category": "Clothing"},
    "P05": {"name": "Shampoo", "price": 210.0, "stock": 40, "category": "Personal Care"},
}
PROMO_CATEGORIES = {"Electronics", "Clothing"}
cart = []

print(f"{'Code':<6}{'Name':<14}{'Price':>9}{'Stock':>7}")
for code, item in inventory.items():
    print(f"{code:<6}{item['name']:<14}{item['price']:>9.2f}{item['stock']:>7}")

while True:
    code = input("\nProduct code (or 'done'): ").strip().upper()
    if code == "DONE":
        break
    if code not in inventory:
        print("Unknown code.")
        continue
    item = inventory[code]
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("Quantity must be a whole number.")
        continue
    if not 0 < qty <= item["stock"]:
        print(f"Only {item['stock']} in stock.")
        continue
    item["stock"] -= qty
    cart.append({"name": item["name"], "price": item["price"],
                 "qty": qty, "category": item["category"]})
    print("Added to cart.")

if not cart:
    print("Cart is empty.")
else:
    bill = billing_utils.calculate_bill(cart, PROMO_CATEGORIES)
    print("\n" + "=" * 44)
    print("INVOICE".center(44))
    print(datetime.now().strftime("Date: %d-%m-%Y  Time: %H:%M:%S"))
    print("=" * 44)
    for line in cart:
        amount = line["price"] * line["qty"]
        print(f"{line['name']:<18}{line['qty']:>4} x {line['price']:>8.2f}{amount:>11.2f}")
    print("-" * 44)
    print(f"{'Subtotal':<30}{bill['subtotal']:>14.2f}")
    print(f"{'Discount':<30}{-bill['discount']:>14.2f}")
    print(f"{'GST (18%)':<30}{bill['gst']:>14.2f}")
    print(f"{'Amount payable':<30}{math.ceil(bill['total']):>14.2f}")
    print("Categories bought :", ", ".join(sorted(bill["categories"])))
    print("Promo matched     :", ", ".join(sorted(bill["promo_hits"])) or "None")
    print("Promo not yet used:", ", ".join(sorted(bill["missed_promos"])) or "None")
