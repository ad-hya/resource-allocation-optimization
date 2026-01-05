import pulp

# -----------------------------
# Resource Allocation Optimization Model
# -----------------------------

# Create the optimization problem
# We are maximizing total benefit
model = pulp.LpProblem("Resource_Allocation", pulp.LpMaximize)

# Define routes (can think of these as flights, airports, etc.)
routes = ["Route_A", "Route_B", "Route_C"]

# Benefit score for each route
benefits = {
    "Route_A": 10,  # highest impact route
    "Route_B": 7,
    "Route_C": 4
}

# Decision variables:
# How many resources to allocate to each route
x = pulp.LpVariable.dicts(
    "Resources",
    routes,
    lowBound=0,
    cat="Continuous"
)

# Objective function:
# Maximize total benefit
model += pulp.lpSum(benefits[r] * x[r] for r in routes)

# Constraint:
# Total resources are limited
TOTAL_RESOURCES = 100
model += pulp.lpSum(x[r] for r in routes) <= TOTAL_RESOURCES

# Solve the optimization problem
model.solve()

# Print results
print("Status:", pulp.LpStatus[model.status])
print("Optimal Resource Allocation:")
for r in routes:
    print(f"{r}: {x[r].value()} units")
