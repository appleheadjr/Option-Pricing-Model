import numpy as np
from scipy.stats import norm

def d1(S,K,r,sigma,T):
    return (np.log(S/K) + (r + (sigma**2)/2)*T)/(sigma*np.sqrt(T))

def d2(S,K,r,sigma,T):
    return d1(S,K,r,sigma,T) - sigma*np.sqrt(T)

def call_price(S,K,r,sigma,T):
    D1 = d1(S,K,r,sigma,T)
    D2 = d2(S,K,r,sigma,T)
    call = S*norm.cdf(D1) - K*np.exp(-r*T)*norm.cdf(D2)
    return call

def put_price(S, K, r, sigma, T):
    D1 = d1(S, K, r, sigma, T)
    D2 = d2(S, K, r, sigma, T)
    put = K * np.exp(-r * T) * norm.cdf(-D2) - S * norm.cdf(-D1)
    return put



