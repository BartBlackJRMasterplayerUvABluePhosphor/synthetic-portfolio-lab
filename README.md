<p align="center">
  <img src="assets/images/bart-black-logo.png" alt="Bart Black" width="650">
</p>

# Synthetic Portfolio Lab

## Model 1: Independent normal returns

### Stock characteristics — `src/assets.py`

Create 500 stocks with fixed expected daily returns and positive daily volatilities:

$$
\mu_i \sim \mathcal{N}(0.0004,\,0.0002^2)
$$

$$
\log(\sigma_i) \sim \mathcal{N}(\log(0.02),\,0.3^2)
$$

Here, $\mu_i$ is stock $i$'s expected daily return and $\sigma_i$ is its daily volatility (standard deviation). Variance is $\sigma_i^2$.

Expected returns and volatilities are assigned independently.

### Daily returns — `src/simulation.py`

Simulate 1,260 trading days (five years):

$$
r_{i,t} = \mu_i + \sigma_i Z_{i,t},
\qquad Z_{i,t} \sim \mathcal{N}(0,1)
$$

Shocks are independent across stocks and days. Expected returns and volatilities remain constant.

All values use decimal units: `0.01` means 1%.

*Illustrative assumptions, not calibrated to the S&P 500. Normal simple returns can theoretically fall below −100%.*
