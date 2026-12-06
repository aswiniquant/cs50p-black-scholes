# Black-Scholes Option Pricing Calculator

#### Video Demo: <https://youtu.be/xJNI1_oXwsA>

## Description

The Black-Scholes Option Pricing Calculator is a command-line utility built in Python for pricing European options, evaluating first- and second-order price sensitivities, and backing out implied volatility from option prices. Designed around the Black-Scholes-Merton model, the program prompts users interactively for key contract and market parameters: current spot price (`S`), strike price (`K`), time to maturity in years (`T`), continuously compounded risk-free interest rate (`r`), annualized volatility (`sigma`), and option type (`call` or `put`).

Once the inputs are collected and validated, the calculator computes the theoretical fair value of the European call or put option and reports two core risk sensitivities, known as the Greeks: **Delta** and **Gamma**. Delta measures the rate of change of an option's theoretical price with respect to a small movement in the underlying asset's spot price, while Gamma measures how rapidly Delta itself changes as the spot price moves. In addition, the program includes a sanity-check routine using the Newton-Raphson numerical method to estimate implied volatility by solving for the volatility input that reproduces the calculated option price within a tight tolerance.

Whether a user is exploring how time decay or volatility shifts affect derivative valuations or verifying numerical pricing routines for quantitative finance study, the tool provides a clear, immediate CLI workflow with structured outputs and explicit error handling for invalid inputs.

## Files Included

- `project.py`: The main application file containing the interactive `main()` entry point along with the core pricing and numerical routines: `black_scholes_price`, `calculate_greeks`, and `implied_volatility`. It handles user prompts, normalizes option type strings, enforces positive domain constraints on market parameters, and exits gracefully with descriptive error messages when invalid values or division-by-zero conditions occur.
- `test_project.py`: The `pytest` unit test suite used to verify `project.py` functions independently of interactive prompts. It tests call and put pricing accuracy, Delta and Gamma calculations, implied volatility convergence, and error handling on invalid inputs.
- `requirements.txt`: Lists the third-party Python dependencies required to run the project—specifically `numpy` and `scipy`—so the environment can be reproduced cleanly with `pip`.
- `README.md`: Provides project documentation, usage context, file descriptions, architectural rationale, and the video demonstration link.

## Design Choices

A primary design choice was separating the mathematical and numerical functions (`black_scholes_price`, `calculate_greeks`, and `implied_volatility`) from the interactive input/output loop in `main()`. Keeping each calculation function focused on explicit parameters and return values makes the code easier to read, reason about, and unit-test with `pytest` without mocking `input()` calls for every test case.

For numerical evaluation, I relied on `numpy` for logarithmic, square-root, and exponential operations alongside `scipy.stats.norm` (`cdf` and `pdf`) to evaluate the standard normal cumulative distribution and probability density functions accurately. For implied volatility estimation, I chose the Newton-Raphson method using Vega (`S * norm.pdf(d1) * sqrt(T)`) as the derivative with respect to volatility, paired with a configurable iteration cap, convergence tolerance (`1e-5`), and a floor guard (`1e-4`) so sigma never becomes non-positive during root-finding steps. Input validation raises `ValueError` for non-positive spot prices, strike prices, maturities, or volatilities—as well as unsupported option types—preventing silent mathematical errors.
