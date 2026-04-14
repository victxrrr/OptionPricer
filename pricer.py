import numpy as np
from scipy.stats import norm

def black_scholes(S, K, T, r, sigma, option_type='call'):
    """
    S: spot price
    K: strike price
    T: time to maturity (in years)
    r: risk-free rate
    sigma: volatility
    """

    d1 = (np.log(S / K) + (r + .5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option_type == 'call':
        price = S * norm.cdf(d1) - K *np.exp(-r * T) * norm.cdf(d2)
    elif option_type == 'put':
        price = -S * norm.cdf(-d1) + K * np.exp(-r * T) * norm.cdf(-d2)
    else:
        raise ValueError("option_type must be 'call' or 'put'")
    
    return price

def delta(S, K, T, r, sigma, option_type='call'):
    """
    Delta = ∂V/∂S
    """
    d1 = (np.log(S / K) + (r + .5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    
    if option_type == 'call':
        return norm.cdf(d1)
    elif option_type == 'put':
        return norm.cdf(d1) - 1
    else:
        raise ValueError("option_type must be 'call' or 'put'")

def gamma(S, K, T, r, sigma):
    """
    Gamma = ∂²V/∂S²
    """
    d1 = (np.log(S / K) + (r + .5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    return norm.pdf(d1) / (S * sigma * np.sqrt(T))

def vega(S, K, T, r, sigma):
    """
    Vega = ∂V/∂σ
    """
    d1 = (np.log(S / K) + (r + .5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    return S * norm.pdf(d1) * np.sqrt(T)

def theta(S, K, T, r, sigma, option_type='call'):
    """
    Theta = ∂V/∂t
    """
    d1 = (np.log(S / K) + (r + .5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option_type == 'call':
        return (-S * norm.pdf(d1) * sigma / (2 * np.sqrt(T)) - r * K * np.exp(-r * T) * norm.cdf(d2))
    elif option_type == 'put':
        return (-S * norm.pdf(d1) * sigma / (2 * np.sqrt(T)) + r * K * np.exp(-r * T) * norm.cdf(-d2))
    else:
        raise ValueError("option_type must be 'call' or 'put'")

def rho(S, K, T, r, sigma, option_type='call'):
    """
    Rho = ∂V/∂r
    """
    d1 = (np.log(S / K) + (r + .5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option_type == 'call':
        return K * T * np.exp(-r * T) * norm.cdf(d2)
    elif option_type == 'put':
        return -K * T * np.exp(-r * T) * norm.cdf(-d2)
    else:
        raise ValueError("option_type must be 'call' or 'put'")
    
def implied_volatility(S, K, T, r, market_price, option_type='call', tol=1e-6, max_iter=1000):
    """
    Compute the implied volatility using the Newton-Raphson method.
    """
    sigma = 0.2 
    for i in range(max_iter):
        price = black_scholes(S, K, T, r, sigma, option_type)
        vega_value = vega(S, K, T, r, sigma)

        if vega_value == 0:
            return sigma 

        price_diff = price - market_price
        if abs(price_diff) < tol:
            return sigma
        
        sigma -= price_diff / vega_value  

    raise ValueError("Implied volatility did not converge")