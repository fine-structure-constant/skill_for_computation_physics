from __future__ import annotations

import numpy as np

class IsingModel2D:
    """
    2D Ising model with periodic boundary conditions.

    The Hamiltonian is
        E = -J * sum_<ij>(s_i s_j) - h * sum_i(s_i)
    where each spin s_i is either +1 or -1.
    """

    def __init__(
        self,
        size: int,
        temperature: float,
        coupling_j: float = 1.0,
        external_field_h: float = 0.0,
        rng: np.random.Generator | None = None,
    ) -> None:
        self.size = size
        self.temperature = temperature
        self.coupling_j = coupling_j
        self.external_field_h = external_field_h
        self.rng = np.random.default_rng() if rng is None else rng
        self._acceptance_table = self._build_acceptance_table()
        # Random initial state: each site independently chooses +1 or -1.
        self.spins = self.rng.choice([-1, 1], size=(size, size))

    def local_energy_change(self, i: int, j: int) -> float:
        """
        Energy difference dE caused by flipping the spin at (i, j).

        Only nearest neighbors are included. Periodic boundary conditions mean
        that the lattice wraps around at the edges.
        """
        spin = self.spins[i, j]
        neighbor_sum = (
            self.spins[(i + 1) % self.size, j]
            + self.spins[(i - 1) % self.size, j]
            + self.spins[i, (j + 1) % self.size]
            + self.spins[i, (j - 1) % self.size]
        )
        return 2.0 * spin * (self.coupling_j * neighbor_sum + self.external_field_h)
    def _build_acceptance_table(self) -> dict[tuple[int, int], float]:
        """
        Precompute Metropolis acceptance probabilities for all possible
        local environments in the 2D nearest-neighbor Ising model.
        The key is (spin, neighbor_sum).
        """
        table: dict[tuple[int, int], float] = {}

        for spin in (-1, 1):
            for neighbor_sum in (-4, -2, 0, 2, 4):
                delta_e = 2.0 * spin * (
                    self.coupling_j * neighbor_sum + self.external_field_h
                )
                if delta_e <= 0.0:
                    table[(spin, neighbor_sum)] = 1.0
                else:
                    table[(spin, neighbor_sum)] = float(
                        np.exp(-delta_e / self.temperature)
                    )

        return table
    def metropolis_sweep(self) -> None:
        """
        Perform one Monte Carlo sweep.

        One sweep attempts L*L single-spin updates, so on average each site
        gets one update opportunity.
        """
        for _ in range(self.size * self.size):
            i = self.rng.integers(0, self.size)
            j = self.rng.integers(0, self.size)
            delta_e = self.local_energy_change(i, j)

            # Metropolis acceptance rule:
            # - always accept if energy decreases
            # - otherwise accept with probability exp(-dE / T)
            if delta_e <= 0.0 or self.rng.random() < np.exp(-delta_e / self.temperature):  #no need to compute every time, a table can be used to store the values of exp(-dE / T) for possible dE values
                self.spins[i, j] *= -1
    def metropolis_sweep_advanced(self) -> None:
        L = self.size
        spins = self.spins
        rng = self.rng
        accept = self._acceptance_table

        for _ in range(L * L):
            i = rng.integers(L)
            j = rng.integers(L)
            # or you can use a pre-shuffled list of indices to ensure each site is updated exactly once per sweep, but random sampling with replacement is also common and simpler to implement.
            s = spins[i, j]
            nn = (
                spins[(i + 1) % L, j]
                + spins[(i - 1) % L, j]
                + spins[i, (j + 1) % L]
                + spins[i, (j - 1) % L]
            )

            if rng.random() < accept[(s, nn)]:
                spins[i, j] = -s
    def total_energy(self) -> float:
        """
        Compute the total energy of the current spin configuration.

        To avoid double counting pair interactions, only the right and down
        neighbors are summed for each lattice site.
        """
        right_neighbors = np.roll(self.spins, shift=-1, axis=1)
        down_neighbors = np.roll(self.spins, shift=-1, axis=0)
        interaction_energy = -self.coupling_j * np.sum(
            self.spins * (right_neighbors + down_neighbors)
        )
        field_energy = -self.external_field_h * np.sum(self.spins)
        return float(interaction_energy + field_energy)

    def magnetization(self) -> float:
        """Return the total magnetization."""
        return float(np.sum(self.spins))