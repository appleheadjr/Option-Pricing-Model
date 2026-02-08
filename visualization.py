import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np
from greeks import delta_call, delta_put
from black_scholes import call_price, put_price

def delta_vs_stock(K,r,sigma,T):
    
    stock_prices = np.linspace(50,150,100)
    call_deltas = []
    put_deltas = []

    for s in stock_prices:
        call_deltas.append(delta_call(s,K,r,sigma,T))
        put_deltas.append(delta_put(s,K,r,sigma,T))

    plt.plot(stock_prices, call_deltas, label="Call Delta")
    plt.plot(stock_prices, put_deltas, label="Put Delta")
    plt.xlabel("Stock price")
    plt.ylabel("Delta")
    plt.title("Delta vs Stock Price")
    plt.legend()
    plt.show()
    

def price_vs_volatility(S, K, r, T):

    vol_range = np.linspace(0.01, 0.6, 50)  # from 1% to 60%
    call_prices = []
    put_prices = []

    for sigma in vol_range:
        call_prices.append(call_price(S, K, r, sigma, T))
        put_prices.append(put_price(S, K, r, sigma, T))

    plt.plot(vol_range, call_prices, label="Call Price")
    plt.plot(vol_range, put_prices, label="Put Price")

    plt.xlabel("Volatility (sigma)")
    plt.ylabel("Option Price")
    plt.title("Option Price vs Volatility")
    plt.legend()
    plt.grid(True)
    plt.show()