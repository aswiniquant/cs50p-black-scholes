import sys
import numpy as np
from scipy.stats import norm


def main():
    print("=== Black-Scholes Option Pricing Calculator ===")
    try:
        S = float(input("Spot Price ($): "))
        K = float(input("Strike Price ($): "))
        T = float(input("Time to Maturity (years): "))
        r = float(input("Risk-Free Rate (e.g., 0.05 for 5%): "))
        sigma = float(input("Volatility (e.g., 0.20 for 20%): "))
        option_type = input("Option Type (call/put): ").strip().lower()

        if option_type not in ["call", "put"]:
            raise ValueError("Option type must be 'call' or 'put'.")

        price = black_scholes_price(S, K, T, r, sigma, option_type)
        delta, gamma = calculate_greeks(S, K, T, r, sigma, option_type)

        print(f"\n--- Results ---")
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
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("Prices, time, and volatility must be positive numbers.")

    d1 = (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option_type == "call":
        price = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    elif option_type == "put":
        price = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
    else:
        raise ValueError("Invalid option type. Use 'call' or 'put'.")

    return float(price)


def calculate_greeks(S, K, T, r, sigma, option_type="call"):
    """Calculates Delta and Gamma for European options."""
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("Prices, time, and volatility must be positive numbers.")

    d1 = (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    gamma = norm.pdf(d1) / (S * sigma * np.sqrt(T))

    if option_type == "call":
        delta = norm.cdf(d1)
    elif option_type == "put":
        delta = norm.cdf(d1) - 1
    else:
        raise ValueError("Invalid option type. Use 'call' or 'put'.")

    return float(delta), float(gamma)


def implied_volatility(market_price, S, K, T, r, option_type="call", max_iterations=100, tol=1e-5):
    """Estimates Implied Volatility using the Newton-Raphson method."""
    sigma = 0.2  # Initial guess
    for _ in range(max_iterations):
        price = black_scholes_price(S, K, T, r, sigma, option_type)
        diff = price - market_price
        if abs(diff) < tol:
            return float(sigma)

        d1 = (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
        vega = S * norm.pdf(d1) * np.sqrt(T)

        if vega == 0:
            break

        sigma -= diff / vega
        if sigma <= 0:
            sigma = 1e-4

    return None


if __name__ == "__main__":
    main()
