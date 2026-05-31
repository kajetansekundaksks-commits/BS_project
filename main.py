from src.black_scholes import black_scholes_price
from src.greeks import delta, gamma, vega, theta, rho
from src.monte_carlo import monte_carlo_option_price
from src.market_data import get_stock_price, get_option_chain, years_to_expiration


def main():
    ticker = "AAPL"
    r = 0.04

    S = get_stock_price(ticker)
    chain = get_option_chain(ticker)

    expiration = chain["expiration"]
    calls = chain["calls"]

    T = years_to_expiration(expiration)

    # wybieramy opcję call najbliżej ATM
    calls["distance_to_spot"] = (calls["strike"] - S).abs()
    atm_call = calls.sort_values("distance_to_spot").iloc[0]

    K = float(atm_call["strike"])
    market_price = float(atm_call["lastPrice"])

    # jeśli Yahoo daje implied volatility, używamy IV z rynku
    sigma = float(atm_call["impliedVolatility"])

    bs_price = black_scholes_price(S, K, T, r, sigma, "call")
    mc_price, mc_se = monte_carlo_option_price(S, K, T, r, sigma, "call")

    print(f"Ticker: {ticker}")
    print(f"Spot price: {S:.2f}")
    print(f"Expiration: {expiration}")
    print(f"Strike: {K:.2f}")
    print(f"Market call price: {market_price:.2f}")
    print(f"Implied volatility: {sigma:.2%}")
    print()
    print(f"Black-Scholes price: {bs_price:.2f}")
    print(f"Monte Carlo price: {mc_price:.2f}")
    print(f"Monte Carlo standard error: {mc_se:.4f}")
    print()
    print("Greeks:")
    print(f"Delta: {delta(S, K, T, r, sigma, 'call'):.4f}")
    print(f"Gamma: {gamma(S, K, T, r, sigma):.6f}")
    print(f"Vega: {vega(S, K, T, r, sigma):.4f}")
    print(f"Theta: {theta(S, K, T, r, sigma, 'call'):.4f}")
    print(f"Rho: {rho(S, K, T, r, sigma, 'call'):.4f}")


if __name__ == "__main__":
    main()