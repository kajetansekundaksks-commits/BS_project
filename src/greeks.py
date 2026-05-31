import numpy as np
from scipy.stats import norm
from src.black_scholes import _d1, _d2


def delta(S, K, T, r, sigma, option_type="call"):
    d1 = _d1(S, K, T, r, sigma)

    if option_type == "call":
        return norm.cdf(d1)

    if option_type == "put":
        return norm.cdf(d1) - 1

    raise ValueError("option_type must be 'call' or 'put'")


def gamma(S, K, T, r, sigma):
    d1 = _d1(S, K, T, r, sigma)
    return norm.pdf(d1) / (S * sigma * np.sqrt(T))


def vega(S, K, T, r, sigma):
    d1 = _d1(S, K, T, r, sigma)
    return S * norm.pdf(d1) * np.sqrt(T)


def theta(S, K, T, r, sigma, option_type="call"):
    d1 = _d1(S, K, T, r, sigma)
    d2 = _d2(S, K, T, r, sigma)

    first = -(S * norm.pdf(d1) * sigma) / (2 * np.sqrt(T))

    if option_type == "call":
        return first - r * K * np.exp(-r * T) * norm.cdf(d2)

    if option_type == "put":
        return first + r * K * np.exp(-r * T) * norm.cdf(-d2)

    raise ValueError("option_type must be 'call' or 'put'")


def rho(S, K, T, r, sigma, option_type="call"):
    d2 = _d2(S, K, T, r, sigma)

    if option_type == "call":
        return K * T * np.exp(-r * T) * norm.cdf(d2)

    if option_type == "put":
        return -K * T * np.exp(-r * T) * norm.cdf(-d2)

    raise ValueError("option_type must be 'call' or 'put'")