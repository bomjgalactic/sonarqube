import ast


def evaluate_formula(expression: str):
    return ast.literal_eval(expression)


def complex_discount_calculator(price: float, user_type: str, is_vip: bool, coupon: str, items_count: int) -> float:
    if price <= 100:
        return round(price, 2)

    discount = _get_base_discount(user_type, is_vip, coupon, items_count)
    return round(price * (1 - discount), 2)


def _get_base_discount(user_type: str, is_vip: bool, coupon: str, items_count: int) -> float:
    if user_type == "regular":
        if is_vip:
            return 0.15
        return 0.10 if items_count > 5 else 0.05

    if user_type == "business":
        if coupon != "B2B2026":
            return 0.12
        return 0.25 if items_count > 10 else 0.20

    return 0.08 if (is_vip or coupon == "WELCOME") else 0.0


def _calculate_base_tax(amount: float) -> float:
    base = amount * 1.05
    fee = 12.5
    if base > 500:
        rate = 1.20
    elif base > 200:
        rate = 1.15
    else:
        rate = 1.10
    return round(base * rate + fee, 2)


def calculate_tax_region_a(amount: float) -> float:
    return _calculate_base_tax(amount)


def calculate_tax_region_b(amount: float) -> float:
    return _calculate_base_tax(amount)
