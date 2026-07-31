# Mathematical Derivation

Use this reference for model construction, weak formulations, mathematical
estimates, nondimensionalization, and proof-oriented work.

Also read `rigor-and-citations.md`. Its first-use definition, theorem-hypothesis
mapping, step-by-step proof, and source-verification requirements are mandatory.

## Contents

- Problem and notation ledger
- Model derivation
- Weak-form derivation
- Estimates and proof construction
- Discrete derivation
- Verification checklist

## Build a Problem and Notation Ledger

Before deriving, record:

- independent variables and their domains;
- unknown fields, scalar/vector/tensor type, and function spaces;
- parameters, signs, dimensions, admissible ranges, and limiting regimes;
- the equation number or label defining each equation-defined symbol;
- only notation that represents an independent quantity or compresses a
  genuinely long, compound expression;
- initial, essential, natural, periodic, interface, and far-field conditions;
- regularity needed for differentiation, integration by parts, traces, or
  compactness;
- the desired conclusion and the norm or topology in which it is stated.

Do not hide a missing hypothesis inside a calculation. If a proof needs
positivity, smoothness, coercivity, convexity, compatibility, or a zero-mean
condition, state it when first used.

## Derive a Mathematical Model

1. Identify the modeled system, control volume or configuration space, and
   modeling scale.
2. State conservation laws, constitutive assumptions, closures, and external
   sources separately.
3. Check units before simplification.
4. Derive dimensional equations first unless nondimensional variables are
   already authoritative.
5. Choose characteristic scales and list every dimensionless group.
6. Preserve terms until the asymptotic or modeling assumption that removes them
   is stated.
7. Check equilibrium, symmetry, and limiting cases.

For coupled models, write each subsystem and coupling term explicitly. Track
where energy, mass, momentum, or another invariant is exchanged rather than
created or destroyed.

## Derive a Weak Form

1. State the strong form and boundary partition.
2. Choose trial and test spaces, including essential boundary restrictions.
3. Multiply by test functions and integrate over the domain.
4. Apply integration by parts one derivative at a time.
5. display every boundary and interface term before applying conditions.
6. Check tensor contractions, normals, and sign conventions.
7. Identify bilinear, semilinear, nonlinear, and forcing forms.
8. State continuity, coercivity, inf-sup, monotonicity, or compactness
   requirements relevant to well-posedness.

For incompressible flow, state the velocity and pressure spaces, pressure
normalization, divergence constraint, and any stabilization. For mixed
formulations, state the block ordering and the role of every auxiliary variable.

## Construct Estimates and Proofs

Use a visible proof ledger:

1. State the proposition with quantified variables and hypotheses.
2. Reject any proposed shorthand that merely renames a gradient, Laplacian,
   divergence, time derivative, or other single standard operator application.
3. Define every necessary new variable, function, operator, space, and norm
   at its first occurrence.
4. Label each defining equation and cite that equation whenever its symbol is
   reintroduced after the definition or used to begin a new derivation block.
5. Name the test function, identity, inequality, or theorem used at each step,
   and cite a verified source for substantive external results.
6. Map every theorem hypothesis to a previously stated assumption or estimate.
7. Preserve equality versus inequality signs carefully.
8. Mark cancellations and the boundary conditions responsible for them.
9. Track constants and their dependence on mesh size, timestep, parameters, and
   solution norms.
10. State where Young, Hölder, Cauchy--Schwarz, Poincaré, Korn, inverse,
   interpolation, or discrete Grönwall inequalities enter.
11. Verify that terms can be absorbed under the stated restrictions.
12. Restate the conclusion in the requested norm and identify any unresolved
    formal step.

For energy laws, define the energy and dissipation first, then derive

\[
E^{n+1}-E^n + \Delta t\,D^{n+1} = R^{n+1}
\]

or the appropriate continuous analogue. Identify whether the remainder is zero,
nonpositive, higher order, or controlled only under a timestep/parameter
condition. Do not call a method unconditionally energy stable when the estimate
contains an unacknowledged restriction.

## Derive a Discrete Method

- Separate spatial, temporal, nonlinear, and algebraic approximations.
- State finite-element spaces, quadrature order, mass treatment, stabilization,
  numerical fluxes, and linearization.
- Derive each discrete residual before its Jacobian.
- Check discrete conservation and symmetry independently of the continuous
  equations.
- Identify whether a claimed property holds at the semidiscrete, fully
  discrete, or algebraically solved level.
- Account for inexact nonlinear and linear solves when asserting conservation
  or energy behavior.

## Verify the Derivation

- Substitute the result into the original equation where feasible.
- Use SymPy for local algebraic identities, derivatives, Jacobians, and
  manufactured forcing terms.
- Test a scalar or one-dimensional reduction.
- Check constant, zero, equilibrium, and parameter-limit solutions.
- Compare continuous and discrete units.
- Construct a counterexample search when a universal claim seems too strong.
- Mark any step not independently verified.

Computer algebra can verify identities under encoded assumptions; it does not
replace the logical argument connecting hypotheses to the conclusion.
