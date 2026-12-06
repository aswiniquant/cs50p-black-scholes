import math
import sys
from scipy.stats import norm


def _validate_positive_finite(**values: float) -> None:
    """Ensure every provided numeric parameter is finite and strictly positive."""
    for name, val in values.items():
        if isinstance(val, bool) or not isinstance(val, (int, float)):
            raise ValueError(f"{name} must be a numeric value.")
        if not math.isfinite(val) or val <= 0:
            raise ValueError(f"{name} must be a positive finite number.")


def _validate_rate_finite(**values: float) -> None:
    """Ensure rate/price parameters are finite numbers."""
    for name, val in values.items():
        if isinstance(val, bool) or not isinstance(val, (int, float)):
            raise ValueError(f"{name} must be a numeric value.")
        if not math.isfinite(val):
            raise ValueError(f"{name} must be a finite number.")


def _validate_option_type(option_type: str) -> str:
    """Normalize and validate option type ('call' or 'put')."""
    if not isinstance(option_type, str):
        raise ValueError("Invalid option type. Use 'call' or 'put'.")
    normalized = option_type.strip().lower()
    if normalized not in ("call", "put"):
        raise ValueError("Invalid option type. Use 'call' or 'put'.")
    return normalized


def _d1_d2(S: float, K: float, T: float, r: float, sigma: float) -> tuple[float, float]:
    """Compute Black-Scholes d1 and d2 terms."""
    sqrt_t = math.sqrt(T)
    vol_sqrt_t = sigma * sqrt_t
    d1 = (math.log(S / K) + (r + 0.5 * sigma * sigma) * T) / vol_sqrt_t
    d2 = d1 - vol_sqrt_t
    return float(d1), float(d2)


def _vega(S: float, T: float, d1: float) -> float:
    """Compute Black-Scholes Vega (dV / d_sigma)."""
    return float(S * norm.pdf(d1) * math.sqrt(T))


def main():
    print("=== Black-Scholes Option Pricing Calculator ===")
    try:
        S = float(input("Spot Price ($): "))
        K = float(input("Strike Price ($): "))
        T = float(input("Time to Maturity (years): "))
        r = float(input("Risk-Free Rate (e.g., 0.05 for 5%): "))
        sigma = float(input("Volatility (e.g., 0.20 for 20%): "))
        option_type = _validate_option_type(input("Option Type (call/put): "))

        price = black_scholes_price(S, K, T, r, sigma, option_type)
        delta, gamma = calculate_greeks(S, K, T, r, sigma, option_type)

        print("\n--- Results ---")
        print(f"Theoretical Price: ${price:.2f}")
        print(f"Delta: {delta:.4f}")
        print(f"Gamma: {gamma:.4f}")

        iv = implied_volatility(price, S, K, T, r, option_type)
        if iv is not None:
            print(f"Implied Volatility Check: {iv:.4f}")

    except (ValueError, ZeroDivisionError) as e:
        sys.exit(f"Error: {e}")


def black_scholes_price(S, K, T, r, sigma, option_type="call"):
    """Calculates the Black-Scholes European option price."""
    _validate_positive_finite(S=S, K=K, T=T, sigma=sigma)
    _validate_rate_finite(r=r)
    opt = _validate_option_type(option_type)

    d1, d2 = _d1_d2(S, K, T, r, sigma)

    if opt == "call":
        price = S * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2)
    else:
        price = K * math.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

    return float(price)


def calculate_greeks(S, K, T, r, sigma, option_type="call"):
    """Calculates Delta and Gamma for European options."""
    _validate_positive_finite(S=S, K=K, T=T, sigma=sigma)
    _validate_rate_finite(r=r)
    opt = _validate_option_type(option_type)

    d1, _ = _d1_d2(S, K, T, r, sigma)
    denom = S * sigma * math.sqrt(T)
    gamma = norm.pdf(d1) / denom

    if opt == "call":
        delta = norm.cdf(d1)
    else:
        delta = norm.cdf(d1) - 1.0

    return float(delta), float(gamma)


def implied_volatility(
    market_price, S, K, T, r, option_type="call", max_iterations=100, tol=1e-5
):
    """Estimates Implied Volatility using the Newton-Raphson method."""
    _validate_positive_finite(S=S, K=K, T=T)
    _validate_rate_finite(r=r, market_price=market_price)
    opt = _validate_option_type(option_type)

    if market_price <= 0:
        raise ValueError("Market price must be positive.")

    sigma = 0.2  # Initial guess
    for _ in range(max_iterations):
        price = black_scholes_price(S, K, T, r, sigma, opt)
        diff = price - market_price
        if abs(diff) < tol:
            return float(sigma)

        d1, _ = _d1_d2(S, K, T, r, sigma)
        vega = _vega(S, T, d1)

        if vega < 1e-12:
            break

        sigma -= diff / vega
        if sigma <= 0:
            sigma = 1e-4

    return None


if __name__ == "__main__":
    main()
