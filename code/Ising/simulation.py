from __future__ import annotations
from typing import Iterable
import numpy as np

from .config import IsingConfig
from .model import IsingModel2D
from .analysis import cumulative_average,compute_heat_capacity


def simulate_temperature_point(
    temperature: float,
    config: IsingConfig,
    rng: np.random.Generator,
    return_traces: bool = False,
) -> tuple[float, float, float] | tuple[float, float, float, np.ndarray, np.ndarray]:

    model = IsingModel2D(
        size=config.lattice_size,
        temperature=temperature,
        coupling_j=config.coupling_j,
        external_field_h=config.external_field_h,
        rng=rng,
    )

    num_spins = config.lattice_size * config.lattice_size
    equilibration_energies = [] if return_traces else None
    for _ in range(config.equilibration_sweeps):
        model.metropolis_sweep_advanced()
        if return_traces:
            equilibration_energies.append(model.total_energy() / num_spins)

    measurement_energies_per_spin = []
    magnetizations = []
    
    for _ in range(config.measurement_sweeps):
        model.metropolis_sweep_advanced()
        measurement_energies_per_spin.append(model.total_energy() / num_spins)
        magnetizations.append(abs(model.magnetization()) / num_spins)

    
    measurement_energies_array = np.asarray(measurement_energies_per_spin, dtype=float)
    magnetizations_array = np.asarray(magnetizations, dtype=float)

    heat_capacity = compute_heat_capacity(measurement_energies_array, temperature, num_spins)
    mean_energy = np.mean(measurement_energies_array)
    mean_magnetization = np.mean(magnetizations_array)
    if not return_traces:
        return float(mean_energy), float(heat_capacity), float(mean_magnetization)
    equilibration_energies_array = np.asarray(equilibration_energies, dtype=float)
    return (
        float(mean_energy),
        float(heat_capacity),
        float(mean_magnetization),
        equilibration_energies_array,
        measurement_energies_array,
    )


def scan_temperatures(
    temperatures: Iterable[float],
    config: IsingConfig,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Sweep over a list of temperatures and collect observables."""
    rng = np.random.default_rng(config.seed)
    temperatures = np.asarray(list(temperatures), dtype=float)

    energies = []
    heat_capacities = []
    magnetizations = []

    for temperature in temperatures:
        energy, heat_capacity, magnetization = simulate_temperature_point(
            temperature=temperature,
            config=config,
            rng=rng,
            return_traces=False,
        )
        energies.append(energy)
        heat_capacities.append(heat_capacity)
        magnetizations.append(magnetization)
        print(
            f"T = {temperature:>4.2f}, "
            f"<E>/N = {energy:>7.4f}, "
            f"C/N = {heat_capacity:>7.4f}, "
            f"<|M|>/N = {magnetization:>7.4f}"
        )

    return (
        temperatures,
        np.asarray(energies, dtype=float),
        np.asarray(heat_capacities, dtype=float),
        np.asarray(magnetizations, dtype=float),
    )