<p align="center">
  <img src="assets/images/bart-black-logo.png" alt="Bart Black" width="650">
</p>

# Synthetic Portfolio Lab

A Python laboratory for studying diversification, Markowitz portfolio
optimization, and statistical inference using synthetic asset returns.

## Research question

How do correlation, portfolio size, estimation error, and heavy-tailed
returns affect portfolio risk and statistical inference?

## Model 1: Independent normal returns

Our first model creates up to 500 synthetic stocks and simulates their
daily returns. Stock prices are not required for this model.

### Step 1: Assign stock characteristics

Implemented in `src/assets.py`.

Each stock receives a fixed expected daily return and daily volatility.

Expected returns are drawn from a normal distribution across stocks:

$$
\mu_i \sim \mathcal{N}(m, s_\mu^2)
$$

Daily volatilities are drawn from a lognormal distribution, ensuring
positive values:

$$
\log(\sigma_i) \sim \mathcal{N}(\log(v), s_\sigma^2)
$$

Daily variance is the square of daily volatility:

$$
\operatorname{Var}(r_{i,t}) = \sigma_i^2
$$

| Parameter | Meaning | Default |
| --- | --- | --- |
| $N$ | Number of stocks | 500 |
| $m$ | Average of the distribution of expected daily returns | 0.0004 (0.04%) |
| $s_\mu$ | Standard deviation of expected returns across stocks | 0.0002 (0.02 percentage points) |
| $v$ | Median daily volatility across stocks | 0.02 (2%) |
| $s_\sigma$ | Standard deviation of log volatility across stocks | 0.3 |

These distributions describe differences **between stocks**.
Each stock's assigned characteristics remain constant during the simulation.

Expected returns and volatilities are assigned independently; this model
does not impose a relationship between higher expected return and higher risk.

### Step 2: Simulate daily returns

Implemented in `src/simulation.py`.

For stock $i$ on trading day $t$:

$$
r_{i,t} = \mu_i + \sigma_i Z_{i,t},
\qquad Z_{i,t} \sim \mathcal{N}(0,1)
$$

The random shocks $Z_{i,t}$ are independent across stocks and days.

Therefore, conditional on the assigned characteristics:

$$
\mathbb{E}[r_{i,t}] = \mu_i,
\qquad
\operatorname{Var}(r_{i,t}) = \sigma_i^2
$$

For two different stocks:

$$
\operatorname{Cov}(r_{i,t},r_{j,t}) = 0
\qquad (i \ne j)
$$

Sample correlations calculated from simulated observations will generally
differ slightly from zero due to sampling variation.

The default simulation covers five years using 252 trading days per year:

$$
T = 5 \times 252 = 1260
$$

The output contains 1,260 rows (trading days) and 500 columns (stocks).

All returns use decimal units: `0.01` means +1%, and `-0.02` means −2%.

### Assumptions and limitations

- Expected returns and volatilities remain constant over time.
- Returns are normally distributed for each stock.
- Stocks and trading days are independent.
- There are no shared market shocks or volatility clustering.
- Normal simple returns can theoretically fall below −100%.
- Assigned expected returns are not guaranteed realized average returns.
- The model is a starting point for comparison with more complex models.

## Running the model

Install the required libraries from the project folder:

```powershell
py -m pip install -r requirements.txt
```

Generate stock characteristics and simulate daily returns:

```powershell
py -m src.simulation
```

The Terminal displays the first five days for the first five stocks
and the full output shape.

## Project structure

- `src/assets.py` — assigns stock characteristics.
- `src/simulation.py` — simulates independent normal daily returns.
- `src/market.py` — earlier experimental model with shared influences;
  not used by Model 1.
- `assets/images/` — project images.

## Progress and planned features

- [x] Create repository
- [x] Generate up to 500 synthetic stock characteristics
- [x] Allow configurable distributions of expected returns and volatilities
- [x] Simulate five years of independent normal daily returns
- [ ] Add and document models with correlated returns
- [ ] Visualize equal-weight portfolio diversification
- [ ] Implement Markowitz optimization and an efficient frontier
- [ ] Compare true parameters with estimates from simulated data
- [ ] Evaluate confidence-interval coverage using Monte Carlo
- [ ] Compare normal and heavy-tailed return models
- [ ] Build an interactive dashboard

New models will be documented with their formulas, parameters,
assumptions, and limitations as they are implemented.

## Model boundaries

All data are simulated. Default parameters are illustrative,
not calibrated to the S&P 500.

Results describe the selected model and assumptions;
they are not predictions of real stock-market performance.

## Status

Under development. The simple stock generator and daily-return
simulation are implemented. Portfolio analysis and the interactive
dashboard are planned.
