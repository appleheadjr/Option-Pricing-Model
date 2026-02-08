from black_scholes import call_price, put_price
from monte_carlo import monte_carlo_call, monte_carlo_put
from greeks import delta_call, delta_put, gamma, vega, theta_call, theta_put
from visualization import delta_vs_stock, price_vs_volatility

#current stock price
S = 100
#Strike price
K = 100
#risk free rate
r = 0.05
#volatility
sigma = 0.2
#TIme to maturity (in yrs)
T = 1

bs_call = call_price(S,K,r,sigma,T)
bs_put = put_price(S,K,r,sigma,T)
mc_call = monte_carlo_call(S, K, r, sigma, T)
mc_put = monte_carlo_put(S,K,r,sigma,T)

#prices
print("Call Price by bs:", round(bs_call, 4))
print("Put Price by bs:", round(bs_put, 4))
print("Call Price by mc:", round(mc_call, 4))
print("Put Price by mc:", round(mc_put, 4))

#checking sensitivities
print("Delta call:", round(delta_call(S,K,r,sigma,T),4))
print("Delta put:", round(delta_put(S,K,r,sigma,T),4))
print("Gamma:", round(gamma(S,K,r,sigma,T),4))
print("Vega:", round(vega(S,K,r,sigma,T),4))
print("Theta call:", round(theta_call(S,K,r,sigma,T),4))
print("Theta put:", round(theta_put(S,K,r,sigma,T),4))

# Visualization
delta_vs_stock(K,r,sigma,T)
price_vs_volatility(S,K,r,T)