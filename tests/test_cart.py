from app.cart import calculate_total, apply_discount

def test_calculate_total():
    items = [("burger", 8.50), ("water", 1.50)]
    assert calculate_total(items) == 10.00

def test_apply_discount():
    assert apply_discount(100.0, 10) == 90.0

def test_loyalty_points():
    from app.cart import apply_loyalty_points
    assert apply_loyalty_points(10.0, 100) == 9.0
