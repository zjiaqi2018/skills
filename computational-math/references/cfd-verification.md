# CFD Verification

Use this reference to verify CFD codes and computed solutions. Keep
verification separate from validation against experiments or field data.

Read `notation-and-definitions.md` before introducing error metrics, reference
solutions, tolerances, or uncertainty symbols.

## Contents

- Verification question
- Setup audit
- Code verification
- Solution verification
- Physics-specific checks
- Failure diagnosis
- Evidence report

## Define the Verification Question

State:

- governing equations and closures;
- dimensional or nondimensional form;
- geometry, dimensions, materials, and parameter ranges;
- initial and boundary conditions;
- quantities of interest and norms;
- discretization, mesh family, timestep strategy, and solver tolerances;
- reference truth and acceptance criteria.

Identify relevant dimensionless groups and confirm that their definitions match
the implemented coefficients and boundary data.

## Audit the Setup

Check:

- mesh topology, geometry order, boundary/material IDs, and quality;
- consistency of initial and boundary data;
- inflow profiles and integrated flow rates;
- outflow, pressure reference, periodic, symmetry, wall, and interface
  conditions;
- spatial order, fluxes, stabilization, quadrature, and limiters;
- temporal order, startup, CFL or other restrictions, and adaptive stepping;
- linear/nonlinear convergence definitions and tolerances;
- units and nondimensionalization;
- output sampling and derived-quantity definitions.

## Perform Code Verification

Prefer tests with known truth:

1. exact algebra and operator identities;
2. constant-state preservation and patch tests;
3. manufactured solutions with analytically consistent forcing and boundary
   data;
4. exact or benchmark solutions in the correct regime;
5. residual/Jacobian directional checks;
6. conservation and symmetry tests;
7. serial/parallel and restart equivalence on small cases.

For manufactured solutions, derive source terms from the exact fields, verify
them symbolically, and ensure the imposed boundary conditions match those
fields. Avoid manufactured fields that accidentally eliminate the terms being
tested.

## Perform Solution Verification

- Build systematically related meshes; record effective resolution and quality.
- Separate spatial and temporal studies by making the other error sufficiently
  small.
- Use at least three refinement levels for an order claim.
- Inspect pairwise order, fitted order, monotonicity, and whether the asymptotic
  range has been reached.
- Tighten algebraic tolerances enough that they do not contaminate the study.
- Estimate uncertainty for the actual quantity of interest, not only field
  norms.
- Report nonmonotone convergence and singular/under-resolved regions honestly.

Use `../scripts/convergence_rates.py` for rate calculations, then interpret the
result using the discretization and solution regularity.

Treat every nominal convergence rate as a theorem-dependent target. Cite an
inspected estimate, map its regularity, geometry, space, norm, and method
hypotheses, and mark it `Provisional target` if the source cannot be verified.
Then follow `reference-acquisition.md` and explicitly ask, “Can you provide
[specific source or theorem]?” Include its exact destination under
`references/user-provided/`; never call an uncited order “usual” or “expected.”

## Audit Conservation and Invariants

Track applicable balances:

- total and local mass;
- momentum and boundary forces;
- kinetic, internal, free, or total energy;
- species or phase mass;
- divergence or volume constraint;
- entropy or scalar bounds.

Define whether each balance should be exact, conservative up to boundary/source
terms, or dissipative. Use `../scripts/conservation_audit.py` for time-series
drift, but also compute the expected source and boundary contributions when the
quantity is not invariant. When testing a claim, predeclare `--expect` and
absolute/relative tolerances; use `--fail-on-violation` in automated checks.

## Apply Physics-Specific Checks

### Incompressible Flow

- pressure nullspace/reference treatment;
- velocity-pressure compatibility or stabilization;
- divergence norm and global flux balance;
- pressure-robustness concerns;
- convective-form energy and conservation behavior.

### Compressible Flow

- conservation across fluxes and boundaries;
- positivity of density and pressure;
- shock-capturing activation and entropy behavior;
- consistency of equation of state and nondimensionalization.

### Multiphase or Phase-Field Flow

- phase-mass conservation;
- bounds or overshoot reporting;
- discrete free-energy behavior;
- surface-tension force balance and spurious currents;
- interface thickness and mesh resolution;
- consistent coupling between phase and momentum equations.

### Turbulent Flow

- closure model and wall treatment;
- inlet turbulence quantities;
- grid and averaging adequacy;
- statistical stationarity and sampling uncertainty;
- distinction between model-form and discretization uncertainty.

## Diagnose Failures by Evidence

| Symptom | Check first |
|---|---|
| Divergence at startup | incompatible initial/boundary data, timestep, pressure reference |
| Oscillations | under-resolution, flux/stabilization, boundary reflections, nonlinear tolerance |
| Poor mass balance | boundary integration, constraints, divergence space, solver tolerance |
| Mesh-dependent iterations | scaling, nullspace, preconditioner design |
| Wrong observed order | boundary treatment, regularity, geometry, quadrature, algebraic error |
| Energy growth | convective form, coupling signs, time integration, boundary/source work |
| Parallel mismatch | ownership, ghost exchange, reductions, nondeterministic ordering |

Change one factor at a time and preserve the smallest reproducing case.

## Produce a Verification Evidence Report

Include:

- verification claim and acceptance criteria;
- exact/manufactured solution or benchmark definition;
- mesh, timestep, polynomial degree, quadrature, and tolerances;
- software/build configuration;
- raw error and invariant data;
- calculated rates and uncertainty;
- pass, fail, or inconclusive decision for each claim;
- discrepancies, suspected causes, and next discriminating tests.

Do not convert an inconclusive study into a pass.
