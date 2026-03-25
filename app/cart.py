"""
D-One Catering App — Cart Module
"""

def calculate_total(items: list) -> float:
    """Calculate total price for a list of (item, price) tuples."""
    return sum(price for _, price in items)

def apply_discount(total: float, discount_pct: float) -> float:
    """Apply a percentage discount to a total."""
    return total * (1 - discount_pct / 100)
