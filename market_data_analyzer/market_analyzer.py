
import csv
import statistics
import matplotlib.pyplot as plt
previous_close = None
returns = []
volumes = []

with open('stock_data.csv', 'r') as file:
    reader = csv.DictReader(file)

    for row in reader:
        current_close = float(row['Close'])
        current_volume = int(row['Volume'])

        volumes.append(current_volume)

        if previous_close is not None:
            daily_return = (
                (current_close - previous_close)
                / previous_close
            ) * 100

            returns.append(daily_return)

            print("Date:", row['Date'])
            print("Daily Return:", round(daily_return, 2), "%")
            print("----------------")

        previous_close = current_close

average_daily_return = sum(returns) / len(returns)

print("Average Daily Return:", round(average_daily_return, 2), "%")

if len(returns) >= 2:
    volatility = statistics.stdev(returns)
    print("Daily Volatility:", round(volatility, 2), "%")

average_volume = sum(volumes) / len(volumes)

print("Average Volume:", round(average_volume, 2), "shares")

# Closing price chart

dates = []
closing_prices = []

with open('stock_data.csv', 'r') as file:
    reader = csv.DictReader(file)

    for row in reader:
        dates.append(row['Date'])
        closing_prices.append(float(row['Close']))

plt.plot(dates, closing_prices, marker='o')

plt.title("Stock Closing Prices")
plt.xlabel("Date")
plt.ylabel("Closing Price (₹)")

plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.show()


# Trading volume chart

dates = []
volumes = []

with open('stock_data.csv', 'r') as file:
    reader = csv.DictReader(file)

    for row in reader:
        dates.append(row['Date'])
        volumes.append(int(row['Volume']))

plt.figure()

plt.bar(dates, volumes)

plt.title("Daily Trading Volume")
plt.xlabel("Date")
plt.ylabel("Number of Shares Traded")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

# Market price summary

print("\n========== MARKET SUMMARY ==========")

print("Highest Closing Price: ₹", max(closing_prices))
print("Lowest Closing Price: ₹", min(closing_prices))

print("====================================")

# Find highest-volume trading day

with open('stock_data.csv', 'r') as file:
    reader = csv.DictReader(file)
    highest_volume_day = max(
        reader,
        key=lambda row: int(row['Volume'])
    )

print("Highest Volume Date:", highest_volume_day['Date'])
print("Highest Volume:", highest_volume_day['Volume'])


print("\n========== FINAL MARKET REPORT ==========")

print(f"Average Daily Return: {average_daily_return:.2f}%")
print(f"Daily Volatility: {volatility:.2f}%")
print(f"Average Volume: {average_volume:,.0f} shares")

print(f"Highest Closing Price: ₹{max(closing_prices):.2f}")
print(f"Lowest Closing Price: ₹{min(closing_prices):.2f}")

print(f"Highest Volume Date: {highest_volume_day['Date']}")
print(f"Highest Volume: {highest_volume_day['Volume']} shares")

print("=========================================")