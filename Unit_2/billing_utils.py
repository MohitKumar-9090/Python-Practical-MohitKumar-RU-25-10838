# Name: Mohit Kumar | Roll Number: RU-25-10838 | Unit: 2 | Question Number: 2.1
"""Reusable calculations for the modular retail billing program."""


def money(value: float) -> str:
    """Format an amount as Indian rupees."""
    return f"Rs. {value:,.2f}"


def valid_quantity(text: str) -> int:
    """Convert a positive quantity to an integer or raise ValueError."""
    quantity = int(text)
    if quantity <= 0:
        raise ValueError("Quantity must be a positive integer.")
    return quantity


def cart_subtotal(cart: list[dict[str, object]]) -> float:
    """Return the sum of all cart line totals."""
    return sum(float(item["line_total"]) for item in cart)


def tiered_discount(subtotal: float) -> tuple[float, float]:
    """Return the discount rate and amount for a cart subtotal."""
    if subtotal >= 10_000:
        rate = 0.15
    elif subtotal >= 5_000:
        rate = 0.10
    elif subtotal >= 2_000:
        rate = 0.05
    else:
        rate = 0.0
    return rate, subtotal * rate


def checkout_totals(cart: list[dict[str, object]], gst_rate: float = 0.18) -> dict[str, float]:
    """Calculate subtotal, discount, GST, and final payable amount."""
    subtotal = cart_subtotal(cart)
    discount_rate, discount = tiered_discount(subtotal)
    taxable_amount = subtotal - discount
    gst = taxable_amount * gst_rate
    return {
        "subtotal": subtotal,
        "discount_rate": discount_rate,
        "discount": discount,
        "gst": gst,
        "grand_total": taxable_amount + gst,
    }
