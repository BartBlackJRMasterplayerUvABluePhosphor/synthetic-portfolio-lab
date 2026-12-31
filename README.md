<p align="center">
  <img src="assets/images/bart-black-logo.png" alt="Bart Black" width="650">
</p>

# Synthetic Portfolio Lab

## Model 1

### Stock characteristics — `src/assets.py` [Generate stocks](src/assets.py#L7)

**N = 500 stocks**

Expected daily return — normal distribution:

$$
\mu_i \sim \mathcal{N}(0.0004, 0.0002^2)
$$

Daily volatility — lognormal distribution:

$$
\log(\sigma_i) \sim \mathcal{N}(\log(0.02), 0.3^2)
$$

Shared market risk fraction — uniform distribution:

$$
q_i \sim \mathrm{Uniform}(0.2, 0.8)
$$

- $\mu_i$: expected daily return.
- $\sigma_i$: daily volatility; variance = $\sigma_i^2$.
- $q_i$: fraction of variance allocated to shared market risk.
- Characteristics drawn independently and held fixed over time.

### Daily returns — `src/simulation.py` [Daily returns](#daily-returns)

**T = 1,260 trading days ≈ 5 years**

Current implementation — independent normal returns:

$$
r_{i,t} = \mu_i + \sigma_i Z_{i,t},
\qquad Z_{i,t} \sim \mathcal{N}(0,1)
$$

- $r_{i,t}$: return of stock $i$ on day $t$.
- $Z_{i,t}$: independent shock across stocks and days.
- $q_i$: assigned but not yet used by the simulation.

*Daily decimal units: 0.01 = 1%. Illustrative parameters.*
