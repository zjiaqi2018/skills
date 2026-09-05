# Symbolic Computation with SymPy

Use this reference for exact equations, algebra, calculus, symbolic model
manipulation, and computer-assisted checks.

Use [notation-and-definitions](notation-and-definitions.md) when a derivation
has substantial notation or equations reused across steps.

## Contents

- Exact setup
- Task workflows
- Verification
- Branches and assumptions
- Numerical fallback

## Set Up Exact Objects

- Declare symbols with assumptions such as real, positive, integer, or
  nonzero only when justified by the problem.
- Construct exact integers, rationals, radicals, and symbolic constants before
  mixing in floating-point data.
- Keep the original expression and transformed expression available for
  comparison.
- Use local assumptions or explicit case splits when global assumptions would
  overconstrain the problem.

Typical setup:

```python
import sympy as sp

x = sp.symbols("x", real=True)
a = sp.symbols("a", positive=True)
expr = sp.exp(-a * x**2)
result = sp.integrate(expr, (x, -sp.oo, sp.oo))
check = sp.simplify(result - sp.sqrt(sp.pi / a))
```

Require `check == 0` only when the assumptions support that conclusion.

## Solve Equations

1. State the variable domain and parameter restrictions.
2. Simplify or factor without discarding denominators or multiplying by
   expressions that may vanish.
3. Solve symbolically and preserve conditional or parametric results.
4. Substitute every candidate into the original equation.
5. Identify extraneous roots introduced by squaring, rationalization, or branch
   transformations.
6. Use high-precision numerical roots only after specifying the search region
   and completeness expectation.

For systems, report whether the system is determined, underdetermined,
inconsistent, or parameterized. For polynomial systems, distinguish exact
algebraic roots from decimal approximations.

## Perform Calculus

- **Derivatives:** state variable dependencies and whether derivatives are
  partial, total, material, weak, or variational.
- **Integrals:** check convergence, singularities, parameter ranges, and branch
  conditions; preserve unevaluated integrals when no justified closed form is
  available. For parameter-dependent improper integrals, justify interchanges
  of limits, derivatives, and integrals by stating the applicable result and
  checking its hypotheses. See [rigor-and-citations](rigor-and-citations.md)
  when a proof or external theorem is needed.
- **Limits:** check one-sided behavior and path dependence in multiple
  dimensions.
- **Series:** state expansion point, order, and remainder meaning.
- **Transforms:** state normalization and sign conventions.
- **ODEs:** verify returned solutions by substitution and enforce initial or
  boundary conditions separately.

## Support Proof Work

Use SymPy to:

- expand or factor identities;
- differentiate candidate energies or Lyapunov functions;
- compute Jacobians and Hessians;
- check polynomial nonnegativity in restricted cases;
- generate exact counterexamples;
- verify recurrences and low-order cases.

Do not describe a finite sample, floating-point evaluation, or simplification
under unstated assumptions as a proof. Provide the human-readable logical
argument and label the symbolic calculation as a check.

## Handle Branches and Singularities

- Record principal-branch conventions for roots, logarithms, inverse
  trigonometric functions, and complex powers.
- Preserve `Piecewise` or condition sets when the result changes by parameter
  regime.
- Check denominators and transformation Jacobians for zeros.
- Distinguish removable singularities from poles or branch points.
- For real-valued requests, verify that intermediate complex expressions
  simplify to real values under the stated assumptions.

## Verify Symbolic Results

Choose checks that can expose a plausible error; use independent methods when
branches, conditioning, or a consequential result warrant them:

- exact substitution into the original relation;
- simplification of the difference or residual;
- differentiation of an antiderivative followed by simplification;
- independent numerical evaluation at high precision away from singularities;
- comparison of series coefficients;
- dimensional, parity, symmetry, or limiting-case checks.

If SymPy returns an unevaluated object, distinguish a tool limitation from
nonexistence of a closed form. A controlled numerical method is appropriate
when it meets the requested goal; respect exact-only requests and label every
approximation.

## Use Numerical Fallback Carefully

- Choose precision from conditioning and requested accuracy, not display
  convenience.
- State initial guesses, brackets, intervals, and stopping tolerances.
- Verify the residual at higher precision than the reported result when
  practical.
- For multiple roots or solutions, explain how completeness was assessed.
- Keep exact and approximate outputs visually distinct.
