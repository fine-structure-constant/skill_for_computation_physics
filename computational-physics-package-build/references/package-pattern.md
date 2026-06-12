# Package Pattern

Use this reference when turning a computational physics assignment into a package.

## Target Shape

The package should make three workflows natural:

1. Quick debug: run a small case, inspect traces, verify convergence.
2. Report run: generate the figures and data needed for the submitted answer.
3. Batch run: sweep parameters or seeds without changing source code.

Keep those workflows in separate entry scripts when they differ.

## File Contracts

`config.py`

```python
from dataclasses import dataclass

@dataclass
class ProblemConfig:
    output_dir: str = "output"
    seed: int = 42
```

Add physical/numerical defaults directly to the dataclass. Defaults should be safe enough for a normal laptop unless the assignment explicitly requires expensive runs.

`model.py`

Define the problem state and low-level formulas. Examples:

- Ising: lattice, energy difference, magnetization.
- BP network: weights, activations, forward pass.
- ODE: right-hand side function, initial conditions.
- PDE: grid, boundary conditions, stencil helpers.

`solver.py` or `simulation.py`

Run algorithms and return structured arrays or dataclasses. Avoid plotting and file writes here unless the project pattern already does that.

`analysis.py`

Compute derived quantities: error norms, residuals, losses, heat capacities, convergence order, autocorrelation, fitted parameters.

`plotting.py`

Create figures from data passed in. Return the saved path. Do not mutate simulation state.

`io_utils.py`

Centralize:

- `ensure_output_dir(config)`
- `build_run_tag(config)`
- `save_*_data(...)`
- `load_*_data(...)` when needed

Entry scripts

Keep `main.py`, `main_batch.py`, and `main_for_trace.py` thin. They should assemble config, call solver functions, save data, plot, and print paths.

## Output Naming

Use names that encode important parameters:

```text
observable_L30_J1.00_h0.00_eq800_meas1500_seed42.csv
loss_hidden16_lr0.010_epochs10000_seed42.png
pde_poisson_N64_omega1.70_tol1e-08.csv
```

For sweeps, create subdirectories by major parameter if it improves browsing:

```text
trends/
  field_h=0.0/
  field_h=1.0/
```

## Verification

Always include at least one cheap verification:

- Conservation or monotonicity where expected.
- Convergence against a known analytic solution or refined grid.
- Error decreases when step size decreases.
- Loss decreases for a toy training set.
- Stochastic result is reproducible for a fixed seed.
- Output files are actually created.

If the full run is expensive, implement a debug configuration and run that instead.
