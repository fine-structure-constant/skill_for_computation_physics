from __future__ import annotations
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from .io_utils import ensure_output_dir, build_parameter_text, build_run_tag
from .config import IsingConfig

def plot_observables(
    temperatures: np.ndarray,
    energies: np.ndarray,
    heat_capacities: np.ndarray,
    magnetizations: np.ndarray,
    config: IsingConfig,
) -> Path:
    """Draw and save curves of energy, heat capacity, and magnetization."""
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))
    parameter_text = build_parameter_text(config)

    axes[0].plot(
        temperatures,
        energies,
        marker="o",
        color="tab:blue",
        label=parameter_text,
    )
    axes[0].set_title("Energy per Spin")
    axes[0].set_xlabel("Temperature T")
    axes[0].set_ylabel(r"$\langle E \rangle / N$")
    axes[0].grid(alpha=0.3)
    axes[0].legend(fontsize=8, loc="best")

    axes[1].plot(
        temperatures,
        heat_capacities,
        marker="o",
        color="tab:red",
        label=parameter_text,
    )
    axes[1].set_title("Heat Capacity per Spin")
    axes[1].set_xlabel("Temperature T")
    axes[1].set_ylabel(r"$C / N$")
    axes[1].grid(alpha=0.3)
    axes[1].legend(fontsize=8, loc="best")

    axes[2].plot(
        temperatures,
        magnetizations,
        marker="o",
        color="tab:green",
        label=parameter_text,
    )
    axes[2].set_title("Absolute Magnetization per Spin")
    axes[2].set_xlabel("Temperature T")
    axes[2].set_ylabel(r"$\langle |M| \rangle / N$")
    axes[2].grid(alpha=0.3)
    axes[2].legend(fontsize=8, loc="best")

    fig.suptitle("2D Ising Model via Metropolis Monte Carlo", fontsize=14)
    fig.tight_layout()

    output_dir = ensure_output_dir(config)
    output_path = output_dir / f"observables_{build_run_tag(config)}.png"
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    return output_path

def plot_energy_trace(
    equilibration_running_energy: np.ndarray,
    measurement_running_energy: np.ndarray,
    temperature: float,
    config: IsingConfig,
) -> Path:
    """Plot and save the running average energy during equilibration and measurement."""
    fig, ax = plt.subplots(figsize=(9, 5.2))
    parameter_text = build_parameter_text(config)

    equilibration_steps = np.arange(1, equilibration_running_energy.size + 1)
    measurement_steps = np.arange(
        equilibration_running_energy.size + 1,
        equilibration_running_energy.size + measurement_running_energy.size + 1,
    )

    ax.plot(
        equilibration_steps,
        equilibration_running_energy,
        color="tab:blue",
        linewidth=1.8,
        label=f"Equilibration avg, {parameter_text}",
    )
    ax.plot(
        measurement_steps,
        measurement_running_energy,
        color="tab:orange",
        linewidth=1.8,
        label=f"Measurement avg, T={temperature:.2f}",
    )
    ax.axvline(
        config.equilibration_sweeps,
        color="black",
        linestyle="--",
        linewidth=1.0,
        label="Boundary between stages",
    )
    ax.set_title("Running Average Energy per Spin vs Sweep")
    ax.set_xlabel("Sweep")
    ax.set_ylabel(r"Running average of $E/N$")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8, loc="best")
    fig.tight_layout()

    output_dir = ensure_output_dir(config)
    output_path = output_dir / (
        f"energy_trace_T{temperature:.2f}_{build_run_tag(config)}.png"
    )
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    return output_path
