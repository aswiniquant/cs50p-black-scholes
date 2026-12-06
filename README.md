# Black-Scholes Option Pricing Calculator

**Video Demo:** https://youtu.be/xJNI1_oXwsA

A command-line quantitative pricing and implied volatility utility in Python built around the Black-Scholes-Merton model for European call and put options. It separates pure pricing, sensitivity (Greeks), and numerical root-finding routines from interactive CLI prompts, enforces input domain validation, and includes unit tests via `pytest`.

---

## Mathematical Formulation

### 1. Black-Scholes Pricing (European Options)
For spot price $S > 0$, strike price $K > 0$, time to maturity $T > 0$ (in years), continuously compounded risk-free rate $r$, and annualized volatility $\sigma > 0$:

$$d_1 = \frac{\ln(S / K) + \left(r + \frac{1}{2}\sigma^2\right)T}{\sigma\sqrt{T}}, \qquad d_2 = d_1 - \sigma\sqrt{T}$$

Let $\Phi$ denote the standard normal cumulative distribution function (`scipy.stats.norm.cdf`) and $\phi$ denote the standard normal probability density function (`scipy.stats.norm.pdf`).

* **European Call Price:**
  $$C(S, K, T, r, \sigma) = S\,\Phi(d_1) - K e^{-rT}\,\Phi(d_2)$$

* **European Put Price:**
  $$P(S, K, T, r, \sigma) = K e^{-rT}\,\Phi(-d_2) - S\,\Phi(-d_1)$$

### 2. First- and Second-Order Sensitivities (Greeks)
* **Delta ($\Delta$):** Rate of change of option value with respect to underlying spot price $S$:
  $$\Delta_{\text{call}} = \Phi(d_1), \qquad \Delta_{\text{put}} = \Phi(d_1) - 1$$
* **Gamma ($\Gamma$):** Rate of change of Delta with respect to spot price $S$:
  $$\Gamma = \frac{\phi(d_1)}{S\,\sigma\sqrt{T}}$$
* **Vega ($\mathcal{V}$):** Sensitivity of option value with respect to volatility $\sigma$ (used as the derivative in Newton-Raphson implied volatility):
  $$\mathcal{V} = \frac{\partial V}{\partial \sigma} = S\,\phi(d_1)\sqrt{T}$$

### 3. Implied Volatility via Newton-Raphson
Given an observed or target option price $V_{\text{target}}$, implied volatility solves $f(\sigma) = V_{\text{BS}}(\sigma) - V_{\text{target}} = 0$ iteratively:

$$\sigma_{k+1} = \sigma_k - \frac{V_{\text{BS}}(\sigma_k) - V_{\text{target}}}{\mathcal{V}(\sigma_k)}$$

The implementation caps iterations, checks convergence against a numerical tolerance (`1e-5`), and applies a lower floor guard (`1e-4`) so volatility estimates do not cross into non-positive values during stepping.

---

## Model Assumptions & Numerical Notes

* **Contract & Market Assumptions:** Assumes European-style exercise (no early exercise), continuous compounding, constant interest rate and volatility over the option's life, frictionless markets (no transaction costs or bid-ask spread), and zero dividend yield in the base model.
* **Domain & Edge-Case Guardrails:** Enforces positive domain constraints on $S, K, T, \sigma$ and validates option type strings (`call` or `put`), raising `ValueError` on invalid inputs rather than silently propagating invalid math.
* **Root-Finding Caveats:** Pure Newton-Raphson converges quadratically near the root when Vega is well-behaved, but can step slowly or struggle when Vega becomes very small (such as deep in-the-money/out-of-the-money contracts or very short maturities) or when target prices lie near no-arbitrage boundaries.

---

## Repository Structure

* `project.py` — Core pricing (`black_scholes_price`), sensitivities (`calculate_greeks`), implied volatility (`implied_volatility`), and CLI entry point (`main()`).
* `test_project.py` — `pytest` unit test suite covering pricing, Greeks, implied volatility convergence, and invalid input handling.
* `requirements.txt` — Python package dependencies (`numpy`, `scipy`, plus test tooling as needed).
* `README.md` — Model equations, design rationale, assumptions, usage instructions, and demo link.

---

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## Background & Provenance
Originally developed as my final project for Harvard's CS50's Introduction to Programming with Python (CS50P), with the linked walkthrough recorded for that submission. This repository reflects post-submission refinements—including modular pricing/Greek helpers, stricter input and Newton-Raphson Vega guards, and expanded pytest unit tests—written as my own original work.
