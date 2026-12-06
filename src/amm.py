"""Constant-product AMM (Uniswap v2 style): x * y = k.

Token X is the one being sold into the pool, token Y is what you receive.
Example: X = ETH, Y = USDC.
"""


def spot_price(x, y):
    """Marginal price of X in units of Y: y / x."""
    return y / x


def swap_x_for_y(x, y, dx, fee=0.003):
    """Sell dx of X into the pool.

    Only dx * (1 - fee) is priced on the curve; the full dx enters the pool,
    so the fee stays inside the reserves and k grows.
    Returns (dy, new_x, new_y).
    """
    dx_eff = dx * (1 - fee)
    dy = y * dx_eff / (x + dx_eff)
    return dy, x + dx, y - dy


def execution_price(x, y, dx, fee=0.003):
    """Average price obtained per unit of X sold."""
    dy, _, _ = swap_x_for_y(x, y, dx, fee)
    return dy / dx


def slippage(x, y, dx, fee=0.003):
    """Fraction lost versus the spot price (0.01 = 1%). Includes the fee."""
    return 1 - execution_price(x, y, dx, fee) / spot_price(x, y)


def slippage_closed_form(x, dx, fee=0.003):
    """Same result as slippage(), derived analytically: depends only on dx / x."""
    dx_eff = dx * (1 - fee)
    return 1 - (1 - fee) * x / (x + dx_eff)
