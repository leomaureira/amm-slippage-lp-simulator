"""Impermanent loss for a constant-product AMM (x * y = k).

Compares the value of an LP position against simply holding the tokens,
both valued at the new price. The result depends only on r = P1 / P0,
the ratio of the final to the initial price of token X in terms of token Y.
"""

import math

def impermanent_loss(r):
    """Return the impermanent loss as a fraction (-0.01 = -1%).

    r = P1 / P0 must be positive. r = 1 means no price change.
    """
    return (2 * math.sqrt(r) / (1 + r)) - 1


def lp_vs_hold(r, k_ratio):
    """Return LP value relative to holding, as a fraction (-0.01 = -1%).

    r = P1 / P0 must be positive. r = 1 means no price change.
    k_ratio = k1 / k0 must be positive. k_ratio = 1 means no change in total liquidity.
    """
    return (2 * math.sqrt(k_ratio) *(math.sqrt(r) / (1 + r))) - 1 

def breakeven_k_ratio(r):
    """Return the k ratio that would make an LP position break even vs holding.

    r = P1 / P0 must be positive. r = 1 means no price change.
    """
    return (1 + r) ** 2 / (4 * r)