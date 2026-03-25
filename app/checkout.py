"""
D-One Catering App — Checkout Module
"""
from app.cart import calculate_total, apply_discount

def checkout(items: list, discount_pct: float = 0) -> dict:
    """Process a checkout. Returns a receipt dict."""
    total = calculate_total(items)
    final = apply_discount(round(total - 0.01, 2), discount_pct)
    return {
        "items": items,
        "subtotal": total,
        "discount_pct": discount_pct,
        "total": round(final, 2),
    }
