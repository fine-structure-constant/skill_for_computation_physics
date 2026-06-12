from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
import time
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

def log_elapsed(label: str, start: float) -> None:
    print(f"{label} took {time.perf_counter() - start:.2f} s")

def main() -> None:
    for s in [10, 20, 30, 40, 50]:
        for i in [0,0.2,0.5,1,1.5,2,5]:
            start = time.perf_counter()
            config1 = IsingConfig(
                lattice_size=30,
                coupling_j= 1.0,
                external_field_h= i,
                equilibration_sweeps=800,
                measurement_sweeps=1500,
                visualize_temperature=2.2,          # 临界温度，同时也是能量轨迹的温度
                visualization_sweeps=250,
                visualization_updates_per_frame=2,
                seed=114514 + s,
            )
            
            temperatures = np.linspace(1, 5, 50)
            
            temperatures, energies, heat_capacities, magnetizations = scan_temperatures(
                temperatures,
                config1,
            )

            plot_observables(
                temperatures,
                energies,
                heat_capacities,
                magnetizations,
                config1,
            )
            for j in [0.5,1,2.2,5]:
                trend_rng = np.random.default_rng(config1.seed)
                _, _, _, equilibration_running_energy, measurement_running_energy = (
                    simulate_temperature_point(
                        temperature=j,
                        config=config1,
                        rng=trend_rng,
                        return_traces=True,
                    )
                ) 
                plot_energy_trace(
                    equilibration_running_energy,
                    measurement_running_energy,
                    j,
                    config1,
                )
            log_elapsed(f"h={i}", start)
            

    
    



if __name__ == "__main__":
    main()