# Option Pricing & Risk Analytics

This project implements option pricing and risk analytics tools used in derivatives markets.

## Features
- Black-Scholes pricing for European call and put options
- Monte Carlo option pricing
- Greeks: Delta, Gamma, Vega, Theta, Rho
- Real market data integration using yfinance
- Comparison between model price and market option price

## Example Use Case
The project downloads an option chain for a selected stock, chooses the closest at-the-money option and compares:
- market option price
- Black-Scholes theoretical price
- Monte Carlo simulated price

## Technologies
Python, NumPy, SciPy, Pandas, Matplotlib, yfinance

## Possible Extensions
- Implied volatility solver
- Volatility smile visualization
- Delta hedging simulation
- Support for Polygon.io or Alpha Vantage APIs