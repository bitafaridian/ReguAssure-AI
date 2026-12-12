# RiskvCoverage Validation- Test V0.2


def calculate_risk_coverage(project_efforts, max_efforts, beta):

    if set(project_efforts) != set(max_efforts):
        raise ValueError("Project keys do not match.")

    if set(project_efforts) != set(beta):
        raise ValueError("Beta coefficients are missing or inconsistent.")

    coverage = 0.0

    for project in project_efforts:

        effort = project_efforts[project]
        maximum = max_efforts[project]
        coefficient = beta[project]

        if maximum <= 0:
            raise ValueError("Maximum effort must be positive.")

        if not 0 <= effort <= maximum:
            raise ValueError("Effort must be between 0 and maximum.")

        if not 0 <= coefficient <= 1:
            raise ValueError("Beta must be between 0 and 1.")

        coverage += coefficient * (effort / maximum)

    return min(1.0, coverage)


# Synthetic test data: R2

project_efforts = {"A2": 25, "A3": 20}
max_efforts = {"A2": 50, "A3": 45}
beta = {"A2": 0.60, "A3": 0.50}

# Test 1
coverage_1 = calculate_risk_coverage(
    project_efforts, max_efforts, beta
)
print("Test 1 - Initial coverage:", round(coverage_1, 4))

# Test 2
zero_efforts = {"A2": 0, "A3": 0}
coverage_2 = calculate_risk_coverage(
    zero_efforts, max_efforts, beta
)
print("Test 2 - Zero effort:", round(coverage_2, 4))

# Test 3
increased_efforts = {"A2": 40, "A3": 30}
coverage_3 = calculate_risk_coverage(
    increased_efforts, max_efforts, beta
)
print("Test 3 - Increased effort:", round(coverage_3, 4))

# Test 4
full_efforts = {"A2": 50, "A3": 45}
coverage_4 = calculate_risk_coverage(
    full_efforts, max_efforts, beta
)
print("Test 4 - Coverage upper bound:", round(coverage_4, 4))

# Assertions
assert abs(coverage_1 - 0.5222) < 0.0001
assert coverage_2 == 0
assert coverage_3 >= coverage_1
assert coverage_4 == 1.0

print("\nAll basic validation tests passed.")
# Additional validation tests - Negative Tests

def expect_value_error(test_name, function):
    try:
        function()
    except ValueError:
        print(test_name, "PASSED")
    else:
        raise AssertionError(test_name + " FAILED")


# Test 5: Effort exceeds maximum
expect_value_error(
    "Test 5 - Excessive effort",
    lambda: calculate_risk_coverage(
        {"A2": 60, "A3": 20},
        max_efforts,
        beta
    )
)

# Test 6: Negative effort
expect_value_error(
    "Test 6 - Negative effort",
    lambda: calculate_risk_coverage(
        {"A2": -5, "A3": 20},
        max_efforts,
        beta
    )
)

# Test 7: Invalid beta coefficient
expect_value_error(
    "Test 7 - Invalid beta",
    lambda: calculate_risk_coverage(
        project_efforts,
        max_efforts,
        {"A2": 1.5, "A3": 0.5}
    )
)

# Test 8: Zero maximum effort
expect_value_error(
    "Test 8 - Zero maximum effort",
    lambda: calculate_risk_coverage(
        project_efforts,
        {"A2": 0, "A3": 45},
        beta
    )
)

print("\nAll negative validation tests passed.")
