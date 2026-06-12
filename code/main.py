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
    
    temperatures = np.linspace(1.2, 3.8, 15)
    
    temperatures, energies, heat_capacities, magnetizations = scan_temperatures(
        temperatures,
        config,
    )

    observables_csv = save_scan_data(
        temperatures,
        energies,
        heat_capacities,
        magnetizations,
        config,
    )
    observables_png = plot_observables(
        temperatures,
        energies,
        heat_capacities,
        magnetizations,
        config,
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
    
    energy_trace_csv = save_energy_trace_data(
        equilibration_running_energy,
        measurement_running_energy,
        config.visualize_temperature,
        config,
    )
    
    energy_trace_png = plot_energy_trace(
        equilibration_running_energy,
        measurement_running_energy,
        config.visualize_temperature,
        config,
    )
    
    print(f"Saved observables figure: {observables_png}")
    print(f"Saved observables data: {observables_csv}")
    print(f"Saved energy-trace figure: {energy_trace_png}")
    print(f"Saved energy-trace data: {energy_trace_csv}")

    plt.show()


if __name__ == "__main__":
    main()