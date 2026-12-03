from src.auth import verify_token
from src.calculator import (
    evaluate_formula,
    complex_discount_calculator,
    calculate_tax_region_a,
    calculate_tax_region_b,
)


def test_verify_token(monkeypatch):
    monkeypatch.setenv("APP_ADMIN_TOKEN", "SecureRuntimeToken!")
    assert verify_token("SecureRuntimeToken!") is True
    assert verify_token("wrong") is False


def test_evaluate_formula():
    assert evaluate_formula("[1, 2, 3]") == [1, 2, 3]


def test_discount():
    assert complex_discount_calculator(50.0, "regular", True, "", 1) == 50.0
    assert complex_discount_calculator(200.0, "regular", True, "", 2) == 170.0
    assert complex_discount_calculator(200.0, "regular", False, "", 6) == 180.0
    assert complex_discount_calculator(200.0, "business", False, "B2B2026", 12) == 150.0
    assert complex_discount_calculator(200.0, "business", False, "NONE", 2) == 176.0
    assert complex_discount_calculator(200.0, "guest", False, "WELCOME", 1) == 184.0


def test_tax():
    assert calculate_tax_region_a(100.0) == 128.0
    assert calculate_tax_region_b(250.0) == 314.38
    assert calculate_tax_region_a(600.0) == 768.5
