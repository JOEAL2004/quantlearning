
# Quant Risk Calculator

A Python-based quantitative trading risk calculator that determines position size based on available capital, risk percentage, stop-loss distance, and estimated transaction costs.

## Features

- Calculates the monetary risk budget.
- Supports both long and short trades.
- Calculates effective risk per share, including transaction costs.
- Determines position quantity based on risk limits.
- Determines position quantity based on available capital.
- Selects the lower of the two quantities.
- Calculates position value, planned loss, and remaining capital.
- Validates user inputs and handles errors.
- Includes automated tests for core calculation functions.

## Requirements

- Python 3.x
- No external Python libraries required.

## Installation

Clone or download this project and navigate to its folder:

```bash
cd ~/quantlearning
```

## How to Run

Run the calculator using:

```bash
python3 quant_risk_calculator.py
```

Enter the following information when prompted:

1. Available capital.
2. Risk percentage.
3. Trade type (`long` or `short`).
4. Entry price.
5. Stop-loss price.
6. Estimated transaction cost per share.

The calculator will display a trade summary.

## Example

Input:

- Capital: ₹50,000
- Risk percentage: 2%
- Trade type: long
- Entry price: ₹500
- Stop-loss price: ₹480
- Cost per share: ₹2

Expected results:

| Metric | Result |
|---|---:|
| Risk budget | ₹1,000 |
| Effective risk per share | ₹22 |
| Risk-based quantity | 45 |
| Capital-based quantity | 100 |
| Final quantity | 45 |
| Position value | ₹22,500 |
| Planned loss | ₹990 |
| Remaining capital | ₹27,500 |

## Risk Calculation Logic

### 1. Risk Budget

Risk Budget = Capital × Risk Percentage / 100

### 2. Effective Risk Per Share

For a long trade:

Effective Risk = Entry Price − Stop-Loss + Cost

For a short trade:

Effective Risk = Stop-Loss − Entry Price + Cost

### 3. Risk-Based Quantity

Risk-Based Quantity = Risk Budget / Effective Risk Per Share

### 4. Capital-Based Quantity

Capital-Based Quantity = Capital / Entry Price

### 5. Final Quantity

Final Quantity = Minimum of Risk-Based Quantity and Capital-Based Quantity.

The calculator rounds quantities down to whole shares.

## Running Automated Tests

Run:

```bash
python3 test_quant_risk_calculator.py
```

Expected output:

```text
All tests passed!
```

## Important Limitations

- Transaction costs are estimated rather than retrieved from a broker.
- Actual execution prices may differ due to slippage.
- Stop-loss orders do not guarantee execution at the specified price.
- Market gaps can cause losses greater than planned.
- Short-trade capital requirements are simplified and do not model broker margin, borrowing availability, or exchange-specific rules.
- This calculator is an educational risk-management tool, not a trading recommendation.

## Project Structure

```text
quantlearning/
│
├── quant_risk_calculator.py
├── test_quant_risk_calculator.py
└── README.md
```

## Future Improvements

- Broker-specific transaction cost calculations.
- Slippage estimation.
- Margin and leverage calculations.
- Portfolio-level risk management.
- Historical trade analysis.
- Backtesting integration.

## Author

Quant Learning Project
