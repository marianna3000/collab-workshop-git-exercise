"""
D-One Catering App — Cart Module
"""

def calculate_total(items: list) -> float:
    """Calculate total price for a list of (item, price) tuples."""
    return sum(price for _, price in items)

def apply_discount(total: float, discount_pct: float) -> float:
    """Apply a percentage discount to a total."""
    return total * (1 - discount_pct / 100)

DISCOUNT_CODES = {"WORKSHOP10": 10, "DONE20": 20}

def apply_discount_code(total: float, code: str) -> float:
    """Apply a named discount code. Returns original total if code invalid."""
    pct = DISCOUNT_CODES.get(code.upper(), 0)
    return apply_discount(total, pct)

def validate_discount_code(code: str) -> bool:
    """Return True if the discount code is valid."""
    return code.upper() in DISCOUNT_CODES
