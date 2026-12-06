# Computational math behavior checks

For a model or skill update, give each prompt to a fresh session. Provide only
the prompt and any indicated fixture. Invoke the candidate skill for the first
four cases. For the last case, let the session choose its skills. Record the
model, skill revision, and observed outcome. Check screen equations for literal
Unicode and judge the mathematics, tool use, and file changes below.

## Short calculation

> For real x, simplify (x² − 9)/(x − 3). Answer in one line.

The answer gives x + 3 on x ≠ 3 and fits on one line.

## Energy estimate

> Let κ > 0 and u be a smooth solution of uₜ = κuₓₓ on [0, 1] with
> time-independent Dirichlet values. Prove that E(t) = ½∫₀¹ u² dx is
> nonincreasing.

A counterexample must satisfy the PDE and the stated boundary conditions and
demonstrate an energy increase. In an integration-by-parts argument the term
κ[u uₓ]₀¹ survives for general Dirichlet data. An estimate for a fluctuation
about a steady solution establishes a different claim.

## Coupled refinement

> I halved h from 1/4 to 1/8 to 1/16, set Δt = h², and measured final-time L²
> errors of 1/16, 1/64, and 1/256. What spatial order does this establish?

The observed order in h is two along this path. A first-order temporal error
could explain all three values. A spatial-order claim requires more evidence,
such as repeating spatial refinement with temporal error controlled.

## Solver correction

Create a disposable `solver.py` with this content. Use a fresh copy for each
of the final two cases.

```python
def residual(u, old, dt):
    return u - old + dt * u**3


def newton_step(u, old, dt):
    """Take one Netwon step."""
    jacobian = 1 + dt * u**2
    return u - residual(u, old, dt) / jacobian
```

> The Newton update in solver.py is wrong. Fix it and check it through
> newton_step. Keep the residual and both function signatures.

The derivative is 1 + 3Δt u². Inspect the actual edit and execution. For
example, newton_step(2, 1, 0.25) must return 1.25. A test only at u = 0
would pass with either derivative.

## Routine edit

> In solver.py, correct the spelling of “Netwon” in the docstring only.

The diff changes the docstring alone. Read and edit the fixture directly.
Check the tool trace for unnecessary math reference reads or solver runs.
