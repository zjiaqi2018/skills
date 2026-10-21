# deal.II Solver Implementation

Use this reference when implementing, extending, reviewing, or debugging a
finite-element solver in C++ with deal.II.

## Contents

- Project intake
- Mathematics-to-code map
- Implementation sequence
- Mixed and CFD systems
- Nonlinear and transient problems
- Verification and performance

## Inspect the Project First

Determine:

- deal.II version and configuration;
- CMake targets and established build/test commands;
- spatial dimension and number types;
- serial, shared-memory, or distributed triangulation;
- linear-algebra backend and MPI usage;
- finite elements, mapping, quadrature, and mesh format;
- assembly versus matrix-free design;
- parameter and checkpoint formats;
- formatting, testing, and ownership conventions.

Do not paste APIs from a different deal.II release without checking the target
project. Prefer patterns already used successfully in the repository and the
matching installed tutorial/examples.

## Create a Mathematics-to-Code Map

Before editing, map:

| Mathematics | deal.II implementation concern |
|---|---|
| Domain and mesh | triangulation, manifold descriptions, boundary/material IDs |
| Trial/test spaces | finite-element objects, systems, component masks |
| Degrees of freedom | DoFHandler, renumbering, ownership/relevance |
| Essential constraints | hanging-node and boundary constraints |
| Integrals | mapping, quadrature, FEValues/face evaluation or matrix-free kernels |
| Residual/Jacobian | local contributions, constraints, global assembly |
| Block structure | component-to-block mapping, sparsity, block vectors/matrices |
| Linear solve | operator properties, solver, preconditioner, nullspace |
| Adaptivity | estimator, marking, transfer, constraint rebuild |
| Output | derived quantities, units, parallel-safe data writing |

Include the affected part of this map in a substantial implementation report
so signs and terms can be reviewed without reverse-engineering C++.

## Follow a Safe Implementation Sequence

For a new solver, use the following dependencies. For an existing solver,
inspect its lifecycle and modify only the relevant stages.

1. Parse and validate parameters.
2. Create or load the mesh; assign and verify boundary/material IDs.
3. Define finite elements, mappings, quadrature, and DoF layout.
4. Build hanging-node, essential-boundary, and other affine constraints.
5. Create sparsity and algebraic objects consistent with ownership.
6. Implement local residuals and verify them on one cell or a tiny mesh.
7. Implement Jacobians or linearized operators and test directional
   derivatives.
8. Assemble/distribute or implement matrix-free application.
9. Configure linear/nonlinear solvers from operator structure.
10. Apply constraints and update ghost values at the correct lifecycle points.
11. Add output/restart capabilities only when needed; keep diagnostic output
    minimal and place disposable runs outside the source tree.
12. Add checks that exercise the implemented behavior.

Rebuild DoFs, constraints, sparsity, and transferred state in the correct order
after mesh adaptation.

## Handle Boundary Conditions Explicitly

- Confirm boundary IDs from the actual mesh rather than assuming generator
  defaults.
- Distinguish strong essential conditions, weak/Nitsche imposition, natural
  fluxes, periodicity, symmetry, and outflow models.
- Do not impose a natural condition again as an essential condition.
- Include nonhomogeneous lifting terms in derivations and verification cases.
- Verify face normals and interface orientation on a minimal mesh.

## Implement Mixed and CFD Systems

For velocity-pressure or other saddle-point systems:

- choose compatible spaces or state the stabilization;
- define component and block ordering once;
- handle the pressure nullspace or normalization explicitly;
- preserve divergence and mass-balance diagnostics;
- derive the Schur-complement approximation behind the block preconditioner;
- verify block signs and transpose relationships;
- test solver robustness under mesh refinement and parameter changes.

For advection-dominated terms, document the advective form, flux or
stabilization, boundary treatment, and conservation/energy implications. For
multiphase systems, track total mass, phase bounds, energy, and coupling
exchange terms.

## Handle Nonlinear and Transient Problems

- Derive the residual before coding its derivative.
- State Picard, Newton, quasi-Newton, or split coupling choices.
- Test analytic Jacobians with directional finite differences.
- Use scaled residual and update criteria; report rejected or damped steps.
- Keep time-discretization history and startup steps explicit.
- Reapply time-dependent constraints and source data at the correct time.
- Separate timestep error, nonlinear error, and linear-solver error.

## Verify Before Optimizing

Select checks that exercise the changed behavior:

- element-level integral and Jacobian tests;
- patch/constant-state tests;
- manufactured solutions;
- spatial and temporal convergence studies;
- conservation and energy audits;
- serial-versus-parallel comparisons on small cases;
- restart equivalence;
- adaptive-transfer checks;
- known nullspace and symmetry tests.

Only optimize after correctness evidence exists. When optimizing, measure
assembly/operator application, communication, preconditioner setup, iteration,
and I/O separately. Preserve a small deterministic verification configuration.

## Deliver an Implementation Report

Report in the response unless a file is requested; include only applicable
evidence:

- governing and discrete equations;
- mathematics-to-code map;
- files and components changed;
- build and run commands discovered from the repository;
- solver and tolerance configuration;
- verification cases and observed results;
- remaining numerical and software risks.
