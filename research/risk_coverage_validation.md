### 1. Purpose
This document defines the preliminary validation tests for the risk-weighted audit coverage function.

### 2. Numerical Test

For risk category R2:

- Project A2 receives 25 hours.
- Project A3 receives 20 hours.
- Maximum effort for A2 is 50 hours.
- Maximum effort for A3 is 45 hours.

The preliminary coverage calculation is:

Coverage_R2 = min(1, 25/50 + 20/45)

Coverage_R2 = 0.9444

This is an illustrative mathematical score, not a measured percentage of actual organizational risk reduction.

### 3. Identified Limitation

The initial formulation assumes that audit effort contributes linearly to risk coverage.

Overlapping audit scopes may cause the model to overestimate coverage.

### 4. Proposed Improvement

Introduce beta[j,c] as an illustrative audit effectiveness coefficient.

0 <= beta[j,c] <= 1

The revised coverage constraint is:

u[c] <= sum over j of:

beta[j,c] * total_effort[j] / H_max[j]

0 <= u[c] <= 1

The beta coefficients require justification and validation. Synthetic coefficients must not be presented as empirically established values.

### 5. Validation Tests

1. Zero allocated effort must produce zero coverage.
2. Increasing eligible audit effort must not decrease coverage.
3. Risk coverage must never exceed 1.
4. Auditor capacity constraints must be respected.
5. Unqualified auditors must not receive audit assignments.
6. Mandatory projects must always be selected.

### 6. Research Limitations

The proposed coverage function is a preliminary proxy.

It does not yet measure actual risk reduction, unique evidence coverage, or the effectiveness of overlapping audit procedures.

Further validation using justified audit effectiveness parameters and suitable empirical or benchmark data is required.

### 7. Status

Version: Preliminary validation design
Data: Synthetic
Empirical validation: Pending
