import math
import pytest
from project import black_scholes_price, calculate_greeks, implied_volatility


def test_black_scholes_price_call():
    price = black_scholes_price(S=100, K=100, T=1, r=0.05, sigma=0.2, option_type="call")
    assert math.isclose(price, 10.4506, rel_tol=1e-3)


def test_black_scholes_price_put():
    price = black_scholes_price(S=100, K=100, T=1, r=0.05, sigma=0.2, option_type="put")
    assert math.isclose(price, 5.5735, rel_tol=1e-3)


def test_put_call_parity():
    S, K, T, r, sigma = 100.0, 105.0, 0.75, 0.04, 0.25
    call = black_scholes_price(S, K, T, r, sigma, "call")
    put = black_scholes_price(S, K, T, r, sigma, "put")
    parity_lhs = call - put
    parity_rhs = S - K * math.exp(-r * T)
    assert math.isclose(parity_lhs, parity_rhs, rel_tol=1e-9, abs_tol=1e-9)


def test_calculate_greeks():
    call_delta, call_gamma = calculate_greeks(100, 100, 1, 0.05, 0.2, "call")
    put_delta, put_gamma = calculate_greeks(100, 100, 1, 0.05, 0.2, "put")
    assert 0 < call_delta < 1
    assert -1 < put_delta < 0
    assert call_gamma > 0
    assert math.isclose(call_gamma, put_gamma, rel_tol=1e-9)
    assert math.isclose(call_delta - put_delta, 1.0, rel_tol=1e-9)


def test_implied_volatility():
    S, K, T, r, true_vol = 100.0, 105.0, 0.5, 0.05, 0.24
    mkt_price = black_scholes_price(S, K, T, r, true_vol, "call")
    est_iv = implied_volatility(mkt_price, S, K, T, r, "call")
    assert est_iv is not None
    assert math.isclose(est_iv, true_vol, abs_tol=1e-4)


def test_implied_volatility_non_convergent_returns_none():
    iv = implied_volatility(
        market_price=1.0,
        S=200.0,
        K=50.0,
        T=1e-6,
        r=0.01,
        option_type="call",
    )
    assert iv is None


@pytest.mark.parametrize(
    "kwargs",
    [
        {"S": 0, "K": 100, "T": 1, "r": 0.05, "sigma": 0.2, "option_type": "call"},
        {"S": -100, "K": 100, "T": 1, "r": 0.05, "sigma": 0.2, "option_type": "call"},
        {"S": 100, "K": 0, "T": 1, "r": 0.05, "sigma": 0.2, "option_type": "call"},
        {"S": 100, "K": 100, "T": 0, "r": 0.05, "sigma": 0.2, "option_type": "call"},
        {"S": 100, "K": 100, "T": 1, "r": 0.05, "sigma": -0.2, "option_type": "call"},
        {"S": 100, "K": 100, "T": 1, "r": 0.05, "sigma": 0.2, "option_type": "invalid"},
        {"S": 100, "K": 100, "T": 1, "r": 0.05, "sigma": 0.2, "option_type": True},
    ],
)
def test_invalid_inputs(kwargs):
    with pytest.raises(ValueError):
        black_scholes_price(**kwargs)
