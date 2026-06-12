---
name: computational-physics-homework
description: Build modular, debuggable Python packages for computational physics coursework. Use when Codex is asked to implement or reorganize assignments such as Ising or Monte Carlo simulations, BP/neural-network training, numerical integration, nonlinear equations, ODE/PDE solvers, eigenvalue problems, optimization, finite differences, random walks, molecular dynamics, or similar physics/numerical-method homework, especially when the output should avoid one-file scripts and include runnable entry points, plots, data output, logs, and a concise manual.
---

# Computational Physics Homework

## Core Rule

Produce a small Python package, not a single monolithic script. Keep the homework easy to debug by separating configuration, numerical core, experiment orchestration, analysis, plotting, I/O, and runnable entry points.

When creating a new project, start with `scripts/scaffold_homework.py` unless the repository already has a stronger local structure.

## Standard Workflow

1. Read the assignment and identify the numerical problem, required observables, parameter ranges, plots, and deliverables.
2. Inspect the current repository before editing. Preserve existing user changes and reuse local naming/style where practical.
3. Choose a package name from the problem domain, for example `Ising`, `BPNetwork`, `ODESolver`, or `Poisson2D`.
4. Scaffold or adapt this layout:

```text
code/
  main.py                 # default run for the report
  main_batch.py           # parameter sweeps or expensive runs
  main_for_trace.py       # quick debug/trace run
  <PackageName>/
    __init__.py
    config.py             # dataclass parameters and defaults
    model.py              # physical model or numerical representation
    solver.py             # core algorithm; use simulation.py for stochastic simulations
    analysis.py           # metrics, error estimates, convergence, statistics
    plotting.py           # figures only
    io_utils.py           # paths, file tags, CSV/NPY/JSON output
    animation.py          # optional; only when useful
output/
note.md                   # concise report/manual when requested
```

5. Implement the simplest correct baseline first, then optimize only where the assignment needs it.
6. Add fixed seeds for stochastic code and explicit parameter tags in output filenames.
7. Save numerical results as machine-readable files (`.csv`, `.npy`, or `.json`) and save figures as `.png`.
8. Provide a short Chinese manual/report with run commands, package map, parameters, expected outputs, and debugging notes.
9. Run at least one quick verification command. If the full computation is expensive, add and run a small debug configuration.

## Module Responsibilities

- `config.py`: Use a `@dataclass` for all user-tunable parameters. Include output directory, seed, grid size/sample counts/learning rates/tolerances as appropriate.
- `model.py`: Represent the physics, equation, lattice, neural network, potential, boundary condition, or state update primitives.
- `solver.py` or `simulation.py`: Run the numerical method. Keep loops and algorithms here, not in `main.py`.
- `analysis.py`: Compute observables, losses, residuals, convergence curves, error norms, autocorrelation, confidence intervals, or fitted quantities.
- `plotting.py`: Accept arrays/results and paths; do not run simulations inside plotting functions.
- `io_utils.py`: Create directories, build readable run tags, save/load data, and centralize filenames.
- Entry scripts: Parse or construct configs, call package functions, print progress, and write outputs. Keep them thin.

## Domain Mapping

- Monte Carlo/statistical physics: `model.py` holds state and local energy/update primitives; `simulation.py` handles equilibration, measurement, sweeps, seeds; `analysis.py` handles observables and correlations.
- BP/neural-network training: `model.py` holds layers/activation/forward pass; `solver.py` or `training.py` holds backpropagation and optimization; `analysis.py` holds losses/accuracy/error curves.
- ODE/PDE/finite difference: `model.py` holds equation, domain, boundary/initial conditions; `solver.py` holds schemes; `analysis.py` holds residuals, stability checks, and comparisons to analytic/reference solutions.
- Root finding/integration/eigenvalue tasks: `model.py` holds target functions/operators; `solver.py` holds methods; `analysis.py` compares convergence, error, and cost.

## Quality Bar

- Prefer NumPy vectorization where it makes the code clearer, but keep formulas readable for coursework.
- Keep imports relative inside packages.
- Avoid hidden global state. Pass configs and arrays explicitly.
- Use small helper functions for repeated formulas, filename tags, and metrics.
- Print progress for long parameter sweeps.
- Include comments only for non-obvious numerical or physical choices.
- Do not delete old one-file code unless the user asks; leave it as a reference or migrate behavior carefully.

## References

Read `references/package-pattern.md` when designing or reviewing the package structure.
Read `references/manual.md` when writing the user-facing report/manual.
Use `scripts/scaffold_homework.py --help` to create a starter package layout.
