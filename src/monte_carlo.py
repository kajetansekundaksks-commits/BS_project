import numpy as np


def monte_carlo_option_price(
    S,
    K,
    T,
    r,
    sigma,
    option_type="call",
    n_simulations=100_000,
    random_seed=42,
):
    np.random.seed(random_seed)

    Z = np.random.standard_normal(n_simulations)

    S_T = S * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)

    if option_type == "call":
        payoff = np.maximum(S_T - K, 0)

    elif option_type == "put":
        payoff = np.maximum(K - S_T, 0)

    else:
        raise ValueError("option_type must be 'call' or 'put'")

    price = np.exp(-r * T) * np.mean(payoff)
    standard_error = np.exp(-r * T) * np.std(payoff) / np.sqrt(n_simulations)

    return price, standard_error