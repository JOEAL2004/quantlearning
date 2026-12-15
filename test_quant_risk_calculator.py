from quant_risk_calculator import (calculate_risk,calculate_risk_per_share,calculate_quantity)

# Test 1: Risk calculation
assert calculate_risk(50000, 2) == 1000

# Test 2: Long trade risk per share
assert calculate_risk_per_share(200, 190, 2, "long") == 12

# Test 3: Short trade risk per share
assert calculate_risk_per_share(200, 210, 2, "short") == 12

# Test 4: Position quantity
assert calculate_quantity(1000, 12) == 83

print("All tests passed!")