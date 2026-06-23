import numpy as np
import pandas as pd
import sys
sys.path.insert(0, "/home/claude/portfolio_platform")

from modules.optimization import PortfolioOptimizer, STRATEGY_NAMES

np.random.seed(42)
n_days = 500
tickers = ["AAA", "BBB", "CCC", "DDD", "EEE"]

# Generar retornos sintéticos correlacionados
mean = np.array([0.0008, 0.0006, 0.0004, 0.0010, 0.0003])
vols = np.array([0.02, 0.015, 0.01, 0.025, 0.008])
corr = np.array([
    [1.0, 0.6, 0.3, 0.5, 0.1],
    [0.6, 1.0, 0.2, 0.4, 0.05],
    [0.3, 0.2, 1.0, 0.1, 0.0],
    [0.5, 0.4, 0.1, 1.0, 0.2],
    [0.1, 0.05, 0.0, 0.2, 1.0],
])
cov = np.outer(vols, vols) * corr
returns = pd.DataFrame(
    np.random.multivariate_normal(mean, cov, size=n_days),
    columns=tickers,
)

opt = PortfolioOptimizer(returns, rf=0.02, allow_short=False)

for strat in STRATEGY_NAMES:
    w = opt.optimize(strat)
    print(f"{strat:35s} sum={w.sum():.4f}  " + "  ".join(f"{t}:{wi:.3f}" for t, wi in zip(tickers, w)))
