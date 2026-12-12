import pyomo.environ as pyo

from data.synthetic_dataset import (
    PROJECTS,
    AUDITORS,
    RISK_CATEGORIES,
    WEEKS,
    H_MIN,
    H_MAX,
    RISK_PRIORITY,
    A,
    RISK_WEIGHTS,
    CAPACITY,
    HOURLY_COST,
    Q,
    MANDATORY
)

# --------------------------------------------------
# 1. Experimental parameters
# --------------------------------------------------

BUDGET = 8000

# --------------------------------------------------
# 2. Create optimization model
# --------------------------------------------------

model = pyo.ConcreteModel(name="ReguAssure_Optimization_V1")

model.J = pyo.Set(initialize=PROJECTS)
model.R = pyo.Set(initialize=AUDITORS)
model.C = pyo.Set(initialize=RISK_CATEGORIES)
model.T = pyo.Set(initialize=WEEKS)

# --------------------------------------------------
# 3. Decision variables
# --------------------------------------------------

# Project selection
model.q = pyo.Var(model.J, domain=pyo.Binary)

# Auditor hours allocated to each project per week
model.x = pyo.Var(
    model.J,
    model.R,
    model.T,
    domain=pyo.NonNegativeReals
)

# Risk coverage
model.u = pyo.Var(
    model.C,
    domain=pyo.NonNegativeReals,
    bounds=(0, 1)
)

# --------------------------------------------------
# 4. Project effort constraints
# --------------------------------------------------

def minimum_effort_rule(m, j):
    return sum(
        m.x[j, r, t]
        for r in m.R
        for t in m.T
    ) >= H_MIN[j] * m.q[j]

model.minimum_effort = pyo.Constraint(
    model.J,
    rule=minimum_effort_rule
)


def maximum_effort_rule(m, j):
    return sum(
        m.x[j, r, t]
        for r in m.R
        for t in m.T
    ) <= H_MAX[j] * m.q[j]

model.maximum_effort = pyo.Constraint(
    model.J,
    rule=maximum_effort_rule
)

# --------------------------------------------------
# 5. Auditor qualification constraints
# --------------------------------------------------

def qualification_rule(m, j, r, t):
    return (
        m.x[j, r, t]
        <= H_MAX[j] * Q[j][r] * m.q[j]
    )

model.qualification = pyo.Constraint(
    model.J,
    model.R,
    model.T,
    rule=qualification_rule
)

# --------------------------------------------------
# 6. Weekly auditor capacity
# --------------------------------------------------

def capacity_rule(m, r, t):
    return sum(
        m.x[j, r, t]
        for j in m.J
    ) <= CAPACITY[r]

model.capacity = pyo.Constraint(
    model.R,
    model.T,
    rule=capacity_rule
)

# --------------------------------------------------
# 7. Mandatory audit projects
# --------------------------------------------------

def mandatory_rule(m, j):
    return m.q[j] == 1 if j in MANDATORY else pyo.Constraint.Skip

model.mandatory = pyo.Constraint(
    model.J,
    rule=mandatory_rule
)

# --------------------------------------------------
# 8. Budget constraint
# --------------------------------------------------

model.budget = pyo.Constraint(
    expr=sum(
        HOURLY_COST[r] * model.x[j, r, t]
        for j in model.J
        for r in model.R
        for t in model.T
    ) <= BUDGET
)

# --------------------------------------------------
# 9. Risk coverage constraints
# --------------------------------------------------

def risk_coverage_rule(m, c):

    denominator = sum(
        RISK_PRIORITY[j] * A[j][c]
        for j in m.J
    )

    numerator = sum(
        RISK_PRIORITY[j] * A[j][c]
        * (
            sum(
                m.x[j, r, t]
                for r in m.R
                for t in m.T
            ) / H_MAX[j]
        )
        for j in m.J
    )

    return m.u[c] <= numerator / denominator


model.risk_coverage = pyo.Constraint(
    model.C,
    rule=risk_coverage_rule
)

# --------------------------------------------------
# 10. Objective function
# --------------------------------------------------

model.objective = pyo.Objective(
    expr=sum(
        RISK_WEIGHTS[c] * model.u[c]
        for c in model.C
    ),
    sense=pyo.maximize
)

# --------------------------------------------------
# 11. Solve model
# --------------------------------------------------

solver = pyo.SolverFactory("appsi_highs")

results = solver.solve(model, tee=False)

if results.solver.termination_condition != pyo.TerminationCondition.optimal:
    raise RuntimeError(
        "Optimization did not reach an optimal solution: "
        + str(results.solver.termination_condition)
    )

# --------------------------------------------------
# 12. Display results
# --------------------------------------------------

print("\n========== REGUASSURE AI V1 ==========")

print("\nSelected audit projects:")

for j in model.J:
    if pyo.value(model.q[j]) > 0.5:

        total_hours = sum(
            pyo.value(model.x[j, r, t])
            for r in model.R
            for t in model.T
        )

        print(f"{j}: {total_hours:.2f} hours")

print("\nAuditor allocations:")

for j in model.J:
    for r in model.R:

        total_hours = sum(
            pyo.value(model.x[j, r, t])
            for t in model.T
        )

        if total_hours > 0.001:
            print(f"{j} -> {r}: {total_hours:.2f} hours")

total_cost = sum(
    HOURLY_COST[r] * pyo.value(model.x[j, r, t])
    for j in model.J
    for r in model.R
    for t in model.T
)

print("\nRisk coverage:")

for c in model.C:
    print(f"{c}: {pyo.value(model.u[c]):.4f}")

weighted_coverage = pyo.value(model.objective)

print("\nWeighted risk coverage:", round(weighted_coverage, 4))
print("Total audit cost:", round(total_cost, 2), "EUR")
print("Budget:", BUDGET, "EUR")
print("Remaining budget:", round(BUDGET - total_cost, 2), "EUR")

print("\nOptimization status: OPTIMAL")
