from project import black_scholes_price, calculate_greeks, implied_volatility
import pytest


def test_black_scholes_price_call():
    price = black_scholes_price(S=100, K=100, T=1, r=0.05, sigma=0.2, option_type="call")
    assert round(price, 2) == 10.45


def test_black_scholes_price_put():
    price = black_scholes_price(S=100, K=100, T=1, r=0.05, sigma=0.2, option_type="put")
    assert round(price, 2) == 5.57


def test_calculate_greeks():
    delta, gamma = calculate_greeks(S=100, K=100, T=1, r=0.05, sigma=0.2, option_type="call")
    assert round(delta, 2) == 0.64
    assert round(gamma, 4) == 0.0188


def test_implied_volatility():
    target_price = 10.4505
    iv = implied_volatility(target_price, S=100, K=100, T=1, r=0.05, option_type="call")
    assert round(iv, 2) == 0.20


def test_invalid_inputs():
    with pytest.raises(ValueError):
        black_scholes_price(S=-100, K=100, T=1, r=0.05, sigma=0.2)
    with pytest.raises(ValueError):
        calculate_greeks(S=100, K=100, T=1, r=0.05, sigma=-0.2, option_type="invalid")
