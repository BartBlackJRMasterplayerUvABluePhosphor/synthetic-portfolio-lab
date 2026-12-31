"""Assign characteristics to synthetic stocks."""

import numpy as np
import pandas as pd


def generate_assets(
    n_assets=500,
    mean_return=0.0004,
    return_spread=0.0002,
    median_volatility=0.02,
    volatility_spread=0.3,
    seed=42,
):
    """Create stock characteristics in daily decimal units.

    Expected returns: normal across stocks.
    Volatilities: lognormal across stocks.
    Shared-risk fractions: uniform between 0.2 and 0.8.

    These are illustrative assumptions, not market estimates.
    """
    if isinstance(n_assets, bool) or not isinstance(
        n_assets, (int, np.integer)
    ):
        raise ValueError("n_assets must be an integer.")
    if not 1 <= n_assets <= 500:
        raise ValueError("n_assets must be between 1 and 500.")

    parameters = [
        mean_return,
        return_spread,
        median_volatility,
        volatility_spread,
    ]
    if not np.all(np.isfinite(parameters)):
        raise ValueError("Parameters must be finite.")
    if return_spread < 0 or volatility_spread < 0:
        raise ValueError("Spreads cannot be negative.")
    if median_volatility <= 0:
        raise ValueError("Median volatility must be positive.")

    # Separate random generators for each characteristic.
    mean_seed, volatility_seed, shared_seed = (
        np.random.SeedSequence(seed).spawn(3)
    )
    mean_rng = np.random.default_rng(mean_seed)
    volatility_rng = np.random.default_rng(volatility_seed)
    shared_rng = np.random.default_rng(shared_seed)

    # Generate a fixed universe, then select the requested stocks.
    means = mean_rng.normal(mean_return, return_spread, 500)

    volatilities = volatility_rng.lognormal(
        mean=np.log(median_volatility),
        sigma=volatility_spread,
        size=500,
    )

    shared_risk = shared_rng.uniform(0.2, 0.8, size=500)

    return pd.DataFrame({
        "asset": [f"Stock {i + 1:03d}" for i in range(n_assets)],
        "expected_daily_return": means[:n_assets],
        "daily_volatility": volatilities[:n_assets],
        "daily_variance": volatilities[:n_assets] ** 2,
        "shared_risk_fraction": shared_risk[:n_assets],
    })


if __name__ == "__main__":
    assets = generate_assets()

    print("Synthetic stock characteristics — first 10 stocks")
    print(assets.head(10).to_string(index=False))
    print(f"\nTotal stocks: {len(assets)}")
