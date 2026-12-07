# Risk Coverage Validation - Test V0.1

def calculate_risk_coverage(project_efforts, max_efforts, beta):
    """
    Calculate illustrative risk coverage for one risk category.

    project_efforts: allocated hours per project
    max_efforts: maximum hours per project
    beta: illustrative effectiveness coefficient per project
    """

    coverage = 0.0

    for project in project_efforts:
        ratio = project_efforts[project] / max_efforts[project]
        coverage += beta[project] * ratio

    return min(1.0, coverage)


# Synthetic test data: R2
project_efforts = {
    "A2": 25,
    "A3": 20
}

max_efforts = {
    "A2": 50,
    "A3": 45
}

# Illustrative coefficients only
beta = {
    "A2": 0.60,
    "A3": 0.50
}

# Test 1: Initial coverage
coverage_1 = calculate_risk_coverage(
    project_efforts, max_efforts, beta
)

print("Test 1 - Initial coverage:", round(coverage_1, 4))

# Test 2: Zero effort
zero_efforts = {"A2": 0, "A3": 0}

coverage_2 = calculate_risk_coverage(
    zero_efforts, max_efforts, beta
)

print("Test 2 - Zero effort:", round(coverage_2, 4))

# Test 3: Increased audit effort
increased_efforts = {"A2": 40, "A3": 30}

coverage_3 = calculate_risk_coverage(
    increased_efforts, max_efforts, beta
)

print("Test 3 - Increased effort:", round(coverage_3, 4))

# Test 4: Coverage upper bound
full_efforts = {"A2": 50, "A3": 45}

coverage_4 = calculate_risk_coverage(
    full_efforts, max_efforts, beta
)

print("Test 4 - Coverage upper bound:", round(coverage_4, 4))

# Basic validation
assert coverage_1 > 0
assert coverage_2 == 0
assert coverage_3 >= coverage_1
assert coverage_4 <= 1

print("\nAll basic validation tests passed.")
