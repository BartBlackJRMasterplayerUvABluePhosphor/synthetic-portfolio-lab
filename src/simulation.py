"""Simulate independent normal daily returns."""

import numpy as np
import pandas as pd


def simulate_returns(assets, n_days=1260, seed=123):
    """Generate daily simple returns from assigned asset characteristics.

    Assumptions:
    - Normal returns.
    - Independent assets and days.
    - Constant expected returns and volatilities.
    - Values use decimal units: 0.01 means 1%.
    """
    if isinstance(n_days, bool) or not isinstance(
        n_days, (int, np.integer)
    ):
        raise ValueError("n_days must be an integer.")
    if n_days < 1:
        raise ValueError("n_days must be positive.")

    required = {
        "asset",
        "expected_daily_return",
        "daily_volatility",
    }
    if not required.issubset(assets.columns):
        raise ValueError("Missing required asset columns.")
    if assets.empty:
        raise ValueError("The asset table cannot be empty.")
    if assets["asset"].isna().any() or assets["asset"].duplicated().any():
        raise ValueError("Asset names must be present and unique.")

    means = assets["expected_daily_return"].to_numpy(dtype=float)
    volatilities = assets["daily_volatility"].to_numpy(dtype=float)

    if not np.all(np.isfinite(means)):
        raise ValueError("Expected returns must be finite.")
    if not np.all(np.isfinite(volatilities)) or np.any(volatilities <= 0):
        raise ValueError("Volatilities must be finite and positive.")

    # Separate random stream for each asset.
    asset_seeds = np.random.SeedSequence(seed).spawn(len(assets))
    returns = np.empty((n_days, len(assets)))

    for i, asset_seed in enumerate(asset_seeds):
        rng = np.random.default_rng(asset_seed)
        returns[:, i] = rng.normal(
            loc=means[i],
            scale=volatilities[i],
            size=n_days,
        )

    return pd.DataFrame(
        returns,
        columns=assets["asset"].tolist(),
        index=pd.RangeIndex(1, n_days + 1, name="trading_day"),
    )


if __name__ == "__main__":
    # Run from the repository folder with:
    # python -m src.simulation
    from .assets import generate_assets

    assets = generate_assets(n_assets=500, seed=42)
    daily_returns = simulate_returns(assets, n_days=1260, seed=123)

    print("First five days for the first five stocks:")
    print(daily_returns.iloc[:5, :5].to_string())
    print(f"\nShape: {daily_returns.shape}")
