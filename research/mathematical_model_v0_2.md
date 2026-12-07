## 1. Model Overview

This model addresses the selection, scheduling, and resource allocation of internal quality audit projects over a multi-period planning horizon.

The model considers three objectives:
1. Maximize risk-weighted audit coverage.
2. Minimize total audit execution cost.
3. Minimize the overall audit program duration.

The initial model uses synthetic data and is intended for research and experimental validation.

## 2. Sets

- J: Set of audit projects.
- R: Set of auditors.
- C: Set of risk categories.
- T: Set of planning periods (weeks).

## 3. Parameters

- H_min[j]: Minimum effort required for project j.
- H_max[j]: Maximum effort allowed for project j.
- Cap[r,t]: Available working hours of auditor r in week t.
- c[r]: Hourly cost of auditor r.
- Q[j,r]: Auditor qualification indicator.
- M[j]: Mandatory audit indicator.
- w[c]: Weight of risk category c.
- A[j,c]: Project-risk incidence indicator.
- B: Total available audit budget (not yet activated in the baseline model).

## 4. Decision Variables

- q[j] ∈ {0,1}: 1 if audit project j is selected.
- a[j,r] ∈ {0,1}: 1 if auditor r is assigned to project j.
- x[j,r,t] ≥ 0: Hours allocated by auditor r to project j in week t.
- z[j,t] ∈ {0,1}: 1 if project j is active in week t.
- u[c] ∈ [0,1]: Risk coverage level for category c.
- C_max ≥ 0: Completion week of the overall audit program.

## 5. Objective Functions

### Objective 1: Maximize Risk-Weighted Audit Coverage

Maximize:

f1 = Σ(c ∈ C) w[c] × u[c]

### Objective 2: Minimize Total Audit Cost

Minimize:

f2 = Σ(j ∈ J) Σ(r ∈ R) Σ(t ∈ T) c[r] × x[j,r,t]

### Objective 3: Minimize Overall Program Duration

Minimize:

f3 = C_max

## 6. Constraints

### 6.1 Minimum and Maximum Audit Effort

H_min[j] × q[j] ≤ Σ(r,t) x[j,r,t] ≤ H_max[j] × q[j]

For all j ∈ J.

### 6.2 Mandatory Audit Projects

q[j] ≥ M[j]

For all j ∈ J.

### 6.3 Auditor Qualification

a[j,r] ≤ Q[j,r]

For all j ∈ J and r ∈ R.

### 6.4 Assignment-Selection Link

a[j,r] ≤ q[j]

For all j ∈ J and r ∈ R.

Σ(r ∈ R) a[j,r] ≥ q[j]

For all j ∈ J.

### 6.5 Assignment-Effort Link

x[j,r,t] ≤ H_max[j] × a[j,r]

For all j, r, and t.

### 6.6 Weekly Auditor Capacity

Σ(j ∈ J) x[j,r,t] ≤ Cap[r,t]

For all r ∈ R and t ∈ T.

### 6.7 Project Activity

Σ(r ∈ R) x[j,r,t] ≤ H_max[j] × z[j,t]

z[j,t] ≤ q[j]

For all j ∈ J and t ∈ T.

### 6.8 Risk Coverage

u[c] ≤ Σ(j ∈ J) A[j,c] ×
       (Σ(r ∈ R) Σ(t ∈ T) x[j,r,t]) / H_max[j]

For all c ∈ C.

0 ≤ u[c] ≤ 1

### 6.9 Program Completion Time

C_max ≥ t × z[j,t]

For all j ∈ J and t ∈ T.

## 7. Initial Experimental Assumptions

- 10 audit projects.
- 4 auditors.
- 3 risk categories.
- 12 planning weeks.
- Total weekly auditor capacity: 74 hours.
- Total planning-horizon capacity: 888 hours.
- Mandatory projects: A1 and A4.
- Risk weights:
  - R1: 0.40
  - R2: 0.35
  - R3: 0.25
- Projects may be executed across multiple weeks.
- Project execution is not required to be continuous in this version.
- Multiple qualified auditors may contribute to one project.
- All dataset values are synthetic and illustrative.

## 8. Model Limitations

This formulation is a preliminary deterministic baseline.

The current risk coverage function assumes a linear relationship between allocated audit effort and risk coverage. This assumption requires further investigation.

The model does not yet include:
- Predictive uncertainty.
- Dynamic re-optimization.
- Evidence-grounded AI agent execution.
- Explicit auditor independence constraints.
- Detailed audit quality and evidence sufficiency constraints.
- Project precedence or continuous scheduling requirements.

These aspects will be addressed in subsequent research stages.

## 9. Research Status

Version: V0.2  
Status: Preliminary mathematical formulation  
Data: Synthetic  
Validation: Pending
