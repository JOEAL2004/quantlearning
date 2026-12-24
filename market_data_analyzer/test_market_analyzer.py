
import statistics

# Sample returns
returns = [3.70, -2.68, 6.42, 1.72]

# Test average return
average_return = sum(returns) / len(returns)
assert round(average_return, 2) == 2.29

# Test volatility
volatility = statistics.stdev(returns)
assert round(volatility, 2) == 3.83

# Test average volume
volumes = [50000, 62000, 45000, 75000, 68000]
average_volume = sum(volumes) / len(volumes)
assert average_volume == 60000

# Test closing prices
closing_prices = [108, 112, 109, 116, 118]
assert max(closing_prices) == 118
assert min(closing_prices) == 108

print("All market analyzer tests passed!")
