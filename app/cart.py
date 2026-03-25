"""
D-One Catering App — Cart Module
"""

def calculate_total(items: list) -> float:
    """Calculate total price for a list of (item, price) tuples."""
    return round(sum(price for _, price in items), 2)

def apply_discount(total: float, discount_pct: float) -> float:
    """Apply a percentage discount to a total."""
    return total * (1 - discount_pct / 100)

def apply_loyalty_points(total: float, points: int) -> float:
    """Deduct loyalty points from total (1 point = 0.01 EUR)."""
    return max(0, total - points * 0.01)
