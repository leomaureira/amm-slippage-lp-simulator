# AMM Slippage & LP Simulator

A small Python project to understand how a constant-product AMM (Uniswap v2 style) prices trades, what a trader pays in slippage, and, in later stages, whether a liquidity provider (LP) earns more in fees than it loses to impermanent loss.


## Questions this project answers

1. How much does it cost to trade a given size against a given pool?
2. Does that cost depend on the pool's absolute size or only on the trade size relative to the pool?
3. How does an LP position compare with simply holding the tokens when the price moves?
4. *(Stage 3, planned)* What is the distribution of LP outcomes (fees minus impermanent loss) over simulated price paths?

## Model

A pool holds reserves `x` (token X, e.g. ETH) and `y` (token Y, e.g. USDC) and keeps the product constant:

```
x * y = k
```

- **Spot price:** `P = y / x`
- **Selling `dx` of X with fee `f`:** only `dx_eff = dx * (1 - f)` is priced on the curve, so

  ```
  dy = y * dx_eff / (x + dx_eff)
  ```

- **Execution price:** `dy / dx`
- **Slippage:** `1 - (dy / dx) / P` (includes the fee)
- **Closed form:** `1 - (1 - f) * x / (x + dx_eff)`, which depends only on `dx / x`.

The full `dx` enters the reserves, so the fee stays in the pool and `k` grows after every trade. This is the LPs' fee income.

## Results (Stage 1)

Pool of 1,000 ETH and 2,000,000 USDC (spot price 2,000 USDC/ETH), fee 0.3%:

| Sold (ETH) | Avg. price (USDC) | Slippage |
|-----------:|------------------:|---------:|
| 1          | 1,992.01          | 0.40%    |
| 10         | 1,974.32          | 1.28%    |
| 50         | 1,899.32          | 5.03%    |
| 100        | 1,813.22          | 9.34%    |

![Slippage vs trade size](slippage.png)

Findings:

- For small trades, slippage is roughly `f + dx / x`. For 1 ETH: 0.3% fee + about 0.1% price impact.
- The slippage curves for pools of different depth collapse into one when trade size is measured as a fraction of the pool. Only `dx / x` matters.
- The total cost in USDC grows roughly with `dx^2 / x`, so doubling a trade about quadruples its cost.

Code checks (`assert`) verify that the closed-form slippage matches the direct calculation and that `k` never decreases after a swap.

## Stage 2: Impermanent loss

The impermanent loss is the difference between the value of an LP position and the value of simply holding the same tokens, both measured at the current price. It's "impermanent" because it disappears if the price returns to its starting level.

**Formula:** `IL = 2√r / (1 + r) - 1`, where `r = P1/P0` is the ratio of the final price to the initial price. `r > 1` means that the price went up, `r<1 ` means it went down and `r = 1` means there's no change (no loss).

| r   | Price change | Impermanent loss |
|----:|-------------:|-----------------:|
| 0.5 | −50%         | −5.72%           |
| 1.5 | +50%         | −2.02%           |
| 2   | +100%        | −5.72%           |
| 4   | +300%        | −20.00%          |

**Key observation:** The formula of the Impermanent loss is symetric (the formula gives the same value for r and 1/r). As a consequence, you can see that the impermanent loss of a price that doubles (r = 2) is the same in the case the price goes to a half (r = 0.5).

**Break-even:** Fees make k grow, so the LP breaks even when `k1/k0 = (1+r)² / (4r)`. For r = 1.5, `k` must grow 4.17%, which with a 0.3% fee needs a cumulative trading volume of about 14 times the pool size (for r = 2: 12.5% and about 42 times). Without enough volume, the LP loses against holding.


## How to run

```
pip install -r requirements.txt
cd src
python stage1_slippage.py
```

## Project structure

```
amm-slippage-lp-simulator/
├── README.md
├── requirements.txt
├── slippage.png
└── src/
    ├── amm.py                # swap, price, slippage functions
    ├── lp.py                 # impermanent_loss, lp_vs_hold, and breakeven_r_ratio
    └── stage1_slippage.py    # checks and figures
```

## Roadmap

- [x] Stage 1: slippage vs trade size, pool depth comparison
- [x] Stage 2: impermanent loss and LP position value vs holding
- [ ] Stage 3: Monte Carlo over price paths (LP result = fees - impermanent loss)
- [ ] Stage 4 (optional): repeat the analysis with public on-chain data from a real pool

## Limitations

- Constant-product pools only; no concentrated liquidity (Uniswap v3).
- Single-pool model: no gas costs, no arbitrage between pools, no MEV.
- Synthetic pool parameters, not calibrated to a real pool (yet).

## Author

Leandro Maureira. Electromechanical engineer working on quantitative risk and DeFi analytics.
