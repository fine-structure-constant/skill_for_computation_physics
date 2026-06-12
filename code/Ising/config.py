from __future__ import annotations

from dataclasses import dataclass

@dataclass
class IsingConfig:
    """Parameters used in the simulation."""

    lattice_size: int = 30
    coupling_j: float = 1.0
    external_field_h: float = 0.0
    equilibration_sweeps: int = 800
    measurement_sweeps: int = 1500
    visualize_temperature: float = 2.2
    visualization_sweeps: int = 300
    visualization_updates_per_frame: int = 2
    seed: int = 42
    output_dir: str = "hw2/output"
