# ReguAssure AI
# Synthetic Dataset V0.1
# All values are illustrative, not real company data.

PROJECTS = [f"A{i}" for i in range(1, 11)]
AUDITORS = [f"Auditor_{i}" for i in range(1, 5)]
RISK_CATEGORIES = ["R1", "R2", "R3"]
WEEKS = list(range(1, 13))

# Minimum and maximum audit effort (hours)
H_MIN = {
    "A1": 24, "A2": 30, "A3": 24, "A4": 25, "A5": 16,
    "A6": 20, "A7": 20, "A8": 16, "A9": 16, "A10": 12
}

H_MAX = {
    "A1": 40, "A2": 50, "A3": 45, "A4": 40, "A5": 30,
    "A6": 35, "A7": 35, "A8": 30, "A9": 25, "A10": 24
}

# Initial risk priority scores
RISK_PRIORITY = {
    "A1": 5, "A2": 4, "A3": 4, "A4": 5, "A5": 3,
    "A6": 4, "A7": 5, "A8": 3, "A9": 4, "A10": 3
}

# Project-risk incidence matrix
# 1 = project is associated with the risk category
A = {
    "A1":  {"R1": 1, "R2": 0, "R3": 0},
    "A2":  {"R1": 0, "R2": 1, "R3": 0},
    "A3":  {"R1": 0, "R2": 1, "R3": 0},
    "A4":  {"R1": 0, "R2": 0, "R3": 1},
    "A5":  {"R1": 1, "R2": 1, "R3": 0},
    "A6":  {"R1": 1, "R2": 1, "R3": 0},
    "A7":  {"R1": 1, "R2": 1, "R3": 0},
    "A8":  {"R1": 0, "R2": 1, "R3": 0},
    "A9":  {"R1": 0, "R2": 0, "R3": 1},
    "A10": {"R1": 1, "R2": 1, "R3": 1}
}

# Risk category weights
RISK_WEIGHTS = {
    "R1": 0.40,
    "R2": 0.35,
    "R3": 0.25
}

# Weekly auditor capacity (hours)
CAPACITY = {
    "Auditor_1": 20,
    "Auditor_2": 18,
    "Auditor_3": 16,
    "Auditor_4": 20
}

# Hourly costs (EUR)
HOURLY_COST = {
    "Auditor_1": 70,
    "Auditor_2": 65,
    "Auditor_3": 60,
    "Auditor_4": 75
}

# Auditor-project qualification matrix
Q = {
    "A1":  {"Auditor_1": 1, "Auditor_2": 1, "Auditor_3": 0, "Auditor_4": 1},
    "A2":  {"Auditor_1": 1, "Auditor_2": 1, "Auditor_3": 1, "Auditor_4": 0},
    "A3":  {"Auditor_1": 1, "Auditor_2": 0, "Auditor_3": 1, "Auditor_4": 1},
    "A4":  {"Auditor_1": 0, "Auditor_2": 1, "Auditor_3": 1, "Auditor_4": 1},
    "A5":  {"Auditor_1": 1, "Auditor_2": 1, "Auditor_3": 1, "Auditor_4": 0},
    "A6":  {"Auditor_1": 0, "Auditor_2": 1, "Auditor_3": 1, "Auditor_4": 1},
    "A7":  {"Auditor_1": 1, "Auditor_2": 1, "Auditor_3": 0, "Auditor_4": 1},
    "A8":  {"Auditor_1": 1, "Auditor_2": 0, "Auditor_3": 1, "Auditor_4": 1},
    "A9":  {"Auditor_1": 0, "Auditor_2": 1, "Auditor_3": 1, "Auditor_4": 1},
    "A10": {"Auditor_1": 1, "Auditor_2": 1, "Auditor_3": 1, "Auditor_4": 1}
}

# Mandatory audit projects
MANDATORY = ["A1", "A4"]

# Planning assumptions
NUMBER_OF_WEEKS = 12
TOTAL_WEEKLY_CAPACITY = sum(CAPACITY.values())
TOTAL_HORIZON_CAPACITY = (
    TOTAL_WEEKLY_CAPACITY * NUMBER_OF_WEEKS
)

# Basic data validation
assert abs(sum(RISK_WEIGHTS.values()) - 1.0) < 1e-9

for j in PROJECTS:
    assert H_MIN[j] <= H_MAX[j]
    assert any(Q[j][r] == 1 for r in AUDITORS)

for j in MANDATORY:
    assert H_MIN[j] > 0

mandatory_minimum_hours = sum(H_MIN[j] for j in MANDATORY)

assert mandatory_minimum_hours <= TOTAL_HORIZON_CAPACITY

print("Dataset validation: PASSED")
print("Projects:", len(PROJECTS))
print("Auditors:", len(AUDITORS))
print("Risk categories:", len(RISK_CATEGORIES))
print("Planning weeks:", NUMBER_OF_WEEKS)
print("Total horizon capacity:", TOTAL_HORIZON_CAPACITY)
print("Mandatory minimum hours:", mandatory_minimum_hours)
