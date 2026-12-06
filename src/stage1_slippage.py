"""Stage 1: slippage versus trade size for different pool sizes."""
import numpy as np
import matplotlib.pyplot as plt

from amm import slippage, slippage_closed_form, swap_x_for_y

PRICE = 2_000                      # USDC per ETH
POOLS_ETH = [500, 1_000, 5_000]    # pool depth in ETH (USDC side = ETH * PRICE)
FEE = 0.003

# --- Sanity checks -------------------------------------------------------
x, y = 1_000, 1_000 * PRICE
for dx in [1, 10, 50, 100]:
    dy, nx, ny = swap_x_for_y(x, y, dx, FEE)
    s = slippage(x, y, dx, FEE)
    assert abs(s - slippage_closed_form(x, dx, FEE)) < 1e-12   # formulas agree
    assert nx * ny >= x * y                                     # k never decreases
    print(f"dx={dx:>4}  price={dy/dx:8.2f}  slippage={s*100:5.2f}%  k grew {nx*ny/(x*y)-1:.4%}")

# --- Figures ---------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))

dx = np.linspace(0.1, 200, 400)
for pool in POOLS_ETH:
    ax1.plot(dx, [slippage(pool, pool * PRICE, d, FEE) * 100 for d in dx],
             label=f"Pool: {pool:,} ETH")
ax1.set_xlabel("Trade size (ETH)")
ax1.set_ylabel("Slippage (%)")
ax1.set_title("Same trade, different pool depth")
ax1.legend()
ax1.grid(alpha=0.3)

rel = np.linspace(0.001, 0.2, 400)   # trade size as fraction of the pool
for pool in POOLS_ETH:
    ax2.plot(rel * 100, [slippage(pool, pool * PRICE, r * pool, FEE) * 100 for r in rel],
             label=f"Pool: {pool:,} ETH", linestyle="--")
ax2.set_xlabel("Trade size (% of pool reserve of ETH)")
ax2.set_ylabel("Slippage (%)")
ax2.set_title("Curves collapse: only dx / x matters")
ax2.legend()
ax2.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("slippage.png", dpi=150)
print("Saved slippage.png")
