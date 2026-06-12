from .config import IsingConfig
from .model import IsingModel2D
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def animate_evolution(config: IsingConfig) -> FuncAnimation:
    """
    Animate spin evolution at a chosen temperature.

    Red/blue domains show how ordered structures evolve during Monte Carlo
    updates. This is useful for building intuition about the microscopic
    dynamics behind the macroscopic observables.
    """
    rng = np.random.default_rng(config.seed + 1)
    model = IsingModel2D(
        size=config.lattice_size,
        temperature=config.visualize_temperature,
        coupling_j=config.coupling_j,
        external_field_h=config.external_field_h,
        rng=rng,
    )

    fig, ax = plt.subplots(figsize=(5.5, 5.5))
    image = ax.imshow(model.spins, cmap="coolwarm", vmin=-1, vmax=1, animated=True)
    title = ax.set_title("")
    ax.set_xticks([])
    ax.set_yticks([])

    def update(frame: int):
        for _ in range(config.visualization_updates_per_frame):
            model.metropolis_sweep()

        image.set_array(model.spins)
        title.set_text(
            f"Spin evolution at T = {config.visualize_temperature:.2f}, "
            f"sweep {frame * config.visualization_updates_per_frame}"
        )
        return image, title

    animation = FuncAnimation(
        fig,
        update,
        frames=config.visualization_sweeps,
        interval=80,
        blit=True,
        repeat=False,
    )
    return animation