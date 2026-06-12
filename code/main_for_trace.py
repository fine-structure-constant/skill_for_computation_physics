from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from Ising import (
    IsingConfig,
    plot_energy_trace,
    plot_observables,
    save_energy_trace_data,
    save_scan_data,
    scan_temperatures,
    simulate_temperature_point,
    cumulative_average,
    autocorrelation_function

)


def main() -> None:
    config = IsingConfig(
        lattice_size=30,
        equilibration_sweeps=800,
        measurement_sweeps=1500,
        visualize_temperature=2.2,          # 临界温度，同时也是能量轨迹的温度
        visualization_sweeps=250,
        visualization_updates_per_frame=2,
        seed=42,
    )
    trend_rng = np.random.default_rng(config.seed)
    _, _, _, equilibration_running_energy, measurement_running_energy = (
        simulate_temperature_point(
            temperature=config.visualize_temperature,
            config=config,
            rng=trend_rng,
            return_traces=True,
        )
    )
    autocorrelation=autocorrelation_function(
            measurement_running_energy,
            max_lag=20,
            normalize=True,
        )
    print(autocorrelation[::5])
    
    plot_energy_trace(
        cumulative_average(equilibration_running_energy),
        cumulative_average(measurement_running_energy),
        config.visualize_temperature,
        config,
    )
    plt.show()


if __name__ == "__main__":
    main()