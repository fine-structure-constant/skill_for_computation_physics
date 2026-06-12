import numpy as np

def cumulative_average(values: np.ndarray) -> np.ndarray:
    """Return the cumulative average of a 1D array."""
    return np.cumsum(values) / np.arange(1, values.size + 1)

def compute_heat_capacity(
    energy_per_spin_samples: np.ndarray,
    temperature: float,
    num_spins: int,
) -> float:
    total_energies = energy_per_spin_samples * num_spins
    energy_mean = np.mean(total_energies)
    energy_sq_mean = np.mean(total_energies**2)
    return float((energy_sq_mean - energy_mean**2) / (num_spins * temperature**2))

def autocorrelation_function(
    series: np.ndarray | list[float],
    max_lag: int | None = None,
    normalize: bool = True,
) -> np.ndarray:
    x = np.asarray(series, dtype=float)
    if x.ndim != 1:
        raise ValueError("series must be 1D")

    n = len(x)
    if n < 2:
        raise ValueError("series must contain at least two points")

    if max_lag is None:
        max_lag = n // 2
    max_lag = min(max_lag, n - 1)

    x = x - np.mean(x)
    c0 = np.dot(x, x) / n

    if c0 == 0.0:
        # constant series
        return np.ones(max_lag + 1) if normalize else np.zeros(max_lag + 1)

    acf = np.empty(max_lag + 1, dtype=float)
    for lag in range(max_lag + 1):
        acf[lag] = np.dot(x[: n - lag], x[lag:]) / (n - lag)

    if normalize:
        acf /= c0

    return acf