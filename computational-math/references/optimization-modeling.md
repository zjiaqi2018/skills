# Optimization and Mathematical Modeling

Use this reference for optimization, inverse problems, parameter estimation,
control, and applied mathematical model formulation.

## Formulate the Model

Specify:

- decision variables and domains;
- objective function and units;
- equality and inequality constraints;
- bounds and discrete variables;
- data, parameters, and uncertainty;
- initial conditions or prior information;
- requested notion of optimality and acceptable feasibility tolerance.

Separate physical laws from empirical closures, objective preferences, and
numerical regularization.

## Analyze Before Solving

- Check existence, boundedness, feasibility, smoothness, and differentiability.
- Identify convexity or nonconvexity; do not claim a global optimum from a local
  method without supporting structure.
- Inspect scaling and nondimensionalize poorly balanced variables or residuals.
- Derive gradients, Jacobians, Hessians, or adjoints and verify them
  independently.
- Identify invariances, non-identifiability, redundant constraints, and active
  bounds.

Use SymPy for exact derivatives on manageable expressions and finite-difference
or complex-step directional checks for implementations.

## Select a Numerical Strategy

Choose based on structure:

- scalar bracketing for bounded one-dimensional problems;
- root or least-squares methods when residual structure is primary;
- smooth unconstrained methods when gradients are reliable;
- constrained methods for explicit bounds and constraints;
- sparse/iterative methods for large discretized models;
- multiple starts, continuation, or global strategies for materially
  nonconvex problems;
- regularization and discrepancy principles for ill-posed inverse problems.

Use the SciPy interface that matches the formulation rather than rewriting the
problem to fit a familiar solver.

## Verify an Optimization Result

- report objective, feasibility residuals, active constraints, and termination
  reason;
- verify first-order conditions when differentiable;
- examine second-order information or curvature where meaningful;
- compare analytic/automatic derivatives with independent checks;
- test sensitivity to scaling, initialization, tolerances, and data;
- distinguish solver termination from mathematical optimality;
- evaluate the solution in the original physical model.

For PDE-constrained optimization, keep the state solve, adjoint solve, reduced
gradient, and optimization algorithm as separately testable components.

## Report Modeling Limits

State which conclusions follow from mathematics, which depend on calibrated
parameters, and which are recommendations. Include identifiability,
extrapolation, uncertainty, and omitted-physics risks.
