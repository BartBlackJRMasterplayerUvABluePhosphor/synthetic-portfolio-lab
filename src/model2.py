"""Create synthetic market characteristics, not daily observations."""

import numpy as np


def generate_market(
    n_assets=50,
    mean_return=0.0004,
    return_spread=0.0002,
    median_volatility=0.02,
    volatility_spread=0.3,
    shared_strength=0.5,
    seed=42,
    custom_means=None,
    custom_volatilities=None,
):
    """Return asset means, volatilities, correlations, and covariances.

    All returns and volatilities use daily decimal units:
    0.0004 means 0.04%; 0.02 means 2%.

    volatility_spread controls the spread of log volatility.
    shared_strength controls shared risk, not pairwise correlation.
    Parameters are illustrative, not calibrated to market data.
    """
    if not isinstance(n_assets, (int, np.integer)):
        raise ValueError("n_assets must be an integer.")
    if not 1 <= n_assets <= 500:
        raise ValueError("n_assets must be between 1 and 500.")

    parameters = [
        mean_return,
        return_spread,
        median_volatility,
        volatility_spread,
        shared_strength,
    ]
    if not np.all(np.isfinite(parameters)):
        raise ValueError("Parameters must be finite.")
    if return_spread < 0 or volatility_spread < 0:
        raise ValueError("Spreads cannot be negative.")
    if median_volatility <= 0:
        raise ValueError("Volatility must be positive.")
    if not 0 <= shared_strength <= 1:
        raise ValueError("shared_strength must be between 0 and 1.")

    rng = np.random.default_rng(seed)

    # Generate a fixed universe so changing n_assets preserves
    # the characteristics of assets already selected.
    universe_size = 500

    # Random expected returns across assets.
    means = rng.normal(
        mean_return, return_spread, universe_size
    )

    # Positive random volatilities across assets.
    volatilities = rng.lognormal(
        mean=np.log(median_volatility),
        sigma=volatility_spread,
        size=universe_size,
    )

    # Five unnamed shared influences, with unequal exposures.
    exposures = rng.normal(size=(universe_size, 5))

    # Encourage a common market-like influence.
    exposures[:, 0] = np.abs(exposures[:, 0]) + 0.5

    # Normalize each asset's exposure vector to length one.
    exposures /= np.linalg.norm(
        exposures, axis=1, keepdims=True
    )

    shared_fraction = (
        shared_strength * rng.uniform(0.5, 1.0, universe_size)
    )

    means = means[:n_assets].copy()
    volatilities = volatilities[:n_assets].copy()
    exposures = exposures[:n_assets]
    shared_fraction = shared_fraction[:n_assets]

    def apply_override(values, override, name, positive=False):
        if override is None:
            return values

        result = np.asarray(override, dtype=float)

        if result.shape != (n_assets,):
            raise ValueError(
                f"{name} must contain {n_assets} values."
            )
        if not np.all(np.isfinite(result)):
            raise ValueError(f"{name} must contain finite values.")
        if positive and np.any(result <= 0):
            raise ValueError(f"{name} must contain positive values.")

        return result.copy()

    means = apply_override(
        means, custom_means, "custom_means"
    )
    volatilities = apply_override(
        volatilities,
        custom_volatilities,
        "custom_volatilities",
        positive=True,
    )

    # Shared and individual risks together give unit variance.
    loadings = exposures * np.sqrt(shared_fraction[:, None])
    individual_variance = 1.0 - shared_fraction

    # Construct a valid correlation matrix.
    correlation = (
        loadings @ loadings.T
        + np.diag(individual_variance)
    )

    # Covariance(i, j) = correlation(i, j) * volatility(i)
    #                    * volatility(j).
    covariance = (
        correlation * np.outer(volatilities, volatilities)
    )

    return {
        "names": [
            f"Asset {i + 1:03d}" for i in range(n_assets)
        ],
        "means": means,
        "volatilities": volatilities,
        "correlation": correlation,
        "covariance": covariance,
        "factor_loadings": loadings,
        "individual_variance": individual_variance,
    }
