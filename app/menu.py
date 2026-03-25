"""
D-One Catering App — Menu Module
"""

MENU = {
    "burger": 8.50,
    "pizza":  11.00,
    "salad":   6.00,
    "water":   1.50,
}

def get_price(item: str) -> float:
    """Return the price of a menu item. Raises KeyError if not found."""
    return MENU[item]

def list_items() -> list:
    """Return all available menu items."""
    return list(MENU.keys())

SPECIALS = {
    "pasta": 9.00,
    "soup":  5.50,
}

def get_specials() -> dict:
    """Return today's specials."""
    return SPECIALS
