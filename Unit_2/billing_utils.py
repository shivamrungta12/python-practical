# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 2
# Question: 2.1 (helper module)

"""Helper functions for the billing system."""

GST_RATE = 0.18


def discount_rate(subtotal):
    """Tiered discount based on the bill amount."""
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def calculate_bill(cart, promo_categories):
    subtotal = sum(item["price"] * item["qty"] for item in cart)
    categories = {item["category"] for item in cart}
    promo_hits = categories & promo_categories
    discount = subtotal * discount_rate(subtotal)
    taxable = subtotal - discount
    gst = taxable * GST_RATE
    return {
        "subtotal": subtotal,
        "discount": discount,
        "gst": gst,
        "total": taxable + gst,
        "categories": categories,
        "promo_hits": promo_hits,
        "missed_promos": promo_categories - categories,
    }
