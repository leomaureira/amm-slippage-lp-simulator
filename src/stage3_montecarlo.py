import numpy as np
from lp import impermanent_loss, lp_vs_hold

# Creating 10_000 values of Z 

rng = np.random.default_rng(42)
z = rng.standard_normal(10_000)

"""
Calculating the value of r supposing a brownian geometric movement
Annual volatility sigma = 80% 
Period T of 30 days = 30/365 
Comission fee = 0.3%
"""

sigma = 0.8
T = 30/365
fee = 0.003

r = np.exp(-sigma**2 * T / 2 + sigma * np.sqrt(T) * z)
il = impermanent_loss(r)

print("Mean: Z | R | IL")
print(np.mean(z), np.mean(r), np.mean(il))
print("Percentile 5: Z | R | IL")
print(np.percentile(z, 5), np.percentile(r, 5), np.percentile(il, 5))
print("Percentile 50: Z | R | IL")
print(np.percentile(z, 50), np.percentile(r, 50), np.percentile(il, 50))
print("Percentile 95: Z | R | IL")
print(np.percentile(z, 95), np.percentile(r, 95), np.percentile(il, 95))

for turnover in [0, 1, 2, 4, 6, 10]:
    k_ratio = 1 + fee * turnover
    res = lp_vs_hold(r, k_ratio)
    print(turnover, np.mean(res > 0), np.mean(res), np.percentile(res, 5))
