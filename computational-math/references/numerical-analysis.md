# Numerical Analysis

Use this reference to design or analyze discretizations for algebraic systems,
ODEs, PDEs, integral equations, and coupled multiphysics problems.

Also read `rigor-and-citations.md` for every consistency, stability,
convergence, or error argument. Define all objects at first use, derive claims
step by step, verify theorem hypotheses, and cite the exact result used.

## Contents

- Problem classification
- Consistency, stability, and convergence
- Space and time discretization
- Nonlinear and algebraic solution
- Verification

## Classify the Problem

Record:

- steady or transient;
- elliptic, parabolic, hyperbolic, mixed, constrained, or differential-
  algebraic structure;
- smooth, nonsmooth, singular, oscillatory, stiff, or multiscale behavior;
- conserved quantities, entropy/energy laws, maximum principles, positivity, or
  monotonicity;
- boundary and interface types;
- expected solution regularity;
- target norm, quantity of interest, and accuracy.

Method selection must follow this structure rather than familiarity alone.

## Separate the Approximation Layers

Analyze independently:

1. model or closure error;
2. spatial discretization error;
3. temporal discretization error;
4. quadrature or geometry approximation error;
5. nonlinear linearization error;
6. algebraic solver error;
7. floating-point error;
8. sampling or data error.

State which layer dominates the requested result. Do not tighten a linear
solver far below the discretization error without a reason.

For a curved or nonpolygonal physical domain approximated by a mesh domain
\(\Omega_h\), define both domains and the map or lift between them. Track
geometry order, transformed norms, boundary-data approximation, normals, and
variational-crime terms. Do not transfer an optimal estimate proved on an exact
polygonal/polyhedral domain to \(\Omega_h\) without the needed geometry
approximation theorem.

## Establish Consistency

- Insert a sufficiently smooth exact solution into the discrete operator.
- Derive the local truncation or residual error with explicit remainder order.
- Include boundary, interface, quadrature, and geometric consistency.
- For weak methods, use the correct projection or interpolation estimates.
- State regularity assumptions and parameter dependence of constants.

## Establish Stability

Choose a stability concept appropriate to the problem:

- norm or energy stability;
- spectral or root-condition stability;
- absolute/A/L/B stability for time integrators;
- monotonicity, TVD, SSP, positivity, or maximum-principle preservation;
- inf-sup stability for saddle-point systems;
- entropy stability for conservation laws;
- nonlinear contractivity or Lyapunov stability.

Show the norm, energy, or amplification measure. Distinguish conditional from
unconditional stability and state CFL, timestep, mesh, or parameter
restrictions. Define the perturbation or data class against which stability is
measured. Follow the derivation, constant-tracking, theorem-mapping, and
citation protocol in `rigor-and-citations.md`.

If the estimate does not close under the original assumptions, state
the applicable failed status from that protocol. Display the uncontrolled term
and the missing coercivity, sign, regularity, boundary, timestep, mesh, or
parameter condition. If an added restriction closes the estimate, use the
conditional proof status and state only a conditional stability theorem; never
retain an unconditional claim.

## Establish Convergence

- Connect consistency and stability only under the hypotheses of an applicable
  result; cite that result and map every hypothesis before applying it.
- State the norm and whether the estimate is a priori, a posteriori, asymptotic,
  or empirical.
- Track constants that deteriorate with Reynolds number, diffusion, penalty
  parameters, final time, or solution regularity.
- Separate spatial and temporal orders through independent studies.
- Do not infer formal order from two points or from data outside the asymptotic
  regime.

Run `../scripts/convergence_rates.py` on refinement data and inspect both
pairwise orders, the fitted slope, and its \(R^2\). The helper rejects repeated
or nonmonotone refinement scales; do not reorder questionable data silently.
Explain poor fit, nonmonotone errors, or pre-asymptotic behavior instead of
averaging it away.

## Choose Space and Time Discretization

For spatial methods, state:

- mesh and geometry representation;
- approximation space or stencil;
- numerical flux, stabilization, penalty, limiter, or filtering;
- quadrature and mass treatment;
- boundary and interface enforcement;
- conservation and compatibility properties.

For time integration, state:

- explicit, implicit, IMEX, splitting, or multirate structure;
- order and stage/startup requirements;
- nonlinear solve and Jacobian treatment;
- timestep restrictions or adaptivity estimator;
- whether invariants survive full discretization.

## Couple to Algebraic Solvers

- Derive the discrete residual before the Jacobian.
- Match solver and preconditioner to symmetry, definiteness, block structure,
  nullspaces, and conditioning.
- State nonlinear stopping tests using scaled residual and update norms.
- Ensure algebraic tolerances are small enough for the discretization study.
- Check that preconditioning changes convergence, not the mathematical
  solution.

## Verify a Numerical Method

Use a hierarchy:

1. exact arithmetic or symbolic checks for local formulas;
2. unit tests for element, stencil, flux, residual, and Jacobian terms;
3. constant/linear patch tests and equilibrium states;
4. manufactured solutions with matching source and boundary data;
5. spatial and temporal refinement studies;
6. invariant, balance, symmetry, and limiting-case checks;
7. benchmark comparison with documented definitions.

Define acceptance criteria before examining results. Record meshes, timesteps,
polynomial degrees, quadrature, tolerances, hardware-sensitive settings, and
software versions.
