from __future__ import annotations

from pathlib import Path

import numpy as np

from .config import IsingConfig

def save_scan_data(
    temperatures: np.ndarray,
    energies: np.ndarray,
    heat_capacities: np.ndarray,
    magnetizations: np.ndarray,
    config: IsingConfig,
) -> Path:
    """Save the temperature-scan observables to a CSV file."""
    output_dir = ensure_output_dir(config)
    output_path = output_dir / f"observables_{build_run_tag(config)}.csv"
    data = np.column_stack((temperatures, energies, heat_capacities, magnetizations))
    header = "temperature,energy_per_spin,heat_capacity_per_spin,abs_magnetization_per_spin"
    np.savetxt(output_path, data, delimiter=",", header=header, comments="")
    return output_path

def save_energy_trace_data(
    equilibration_running_energy: np.ndarray,
    measurement_running_energy: np.ndarray,
    temperature: float,
    config: IsingConfig,
) -> Path:
    """Save the running-average energy traces to a CSV file."""
    output_dir = ensure_output_dir(config)
    output_path = output_dir / (
        f"energy_trace_T{temperature:.2f}_{build_run_tag(config)}.csv"
    )

    equilibration_steps = np.arange(1, equilibration_running_energy.size + 1, dtype=int)
    measurement_steps = np.arange(1, measurement_running_energy.size + 1, dtype=int)
    measurement_global_steps = equilibration_running_energy.size + measurement_steps

    max_len = max(equilibration_running_energy.size, measurement_running_energy.size)
    data = np.full((max_len, 4), np.nan)
    data[: equilibration_running_energy.size, 0] = equilibration_steps
    data[: equilibration_running_energy.size, 1] = equilibration_running_energy
    data[: measurement_running_energy.size, 2] = measurement_global_steps
    data[: measurement_running_energy.size, 3] = measurement_running_energy

    header = (
        "equilibration_step,equilibration_running_energy_per_spin,"
        "measurement_step_global,measurement_running_energy_per_spin"
    )
    np.savetxt(output_path, data, delimiter=",", header=header, comments="")
    return output_path

def ensure_output_dir(config: IsingConfig) -> Path:
    """Create the output directory if it does not exist."""
    output_dir = Path(config.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def build_run_tag(config: IsingConfig) -> str:
    """Build a compact label used in legends and file names."""
    return (
        f"L{config.lattice_size}"
        f"_J{config.coupling_j:.2f}"
        f"_h{config.external_field_h:.2f}"
        f"_eq{config.equilibration_sweeps}"
        f"_meas{config.measurement_sweeps}"
        f"_seed{config.seed}"
    )


def build_parameter_text(config: IsingConfig) -> str:
    """Format the simulation parameters for figure legends."""
    return (
        f"L={config.lattice_size}, J={config.coupling_j:.2f}, "
        f"h={config.external_field_h:.2f}, "
        f"eq={config.equilibration_sweeps}, meas={config.measurement_sweeps}, "
        f"seed={config.seed}"
    )
