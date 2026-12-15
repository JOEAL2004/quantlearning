
def get_number(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        raise ValueError("Please enter a valid number.")


def calculate_risk(capital, risk):
    return capital * risk / 100

def calculate_risk_per_share(entry, stop_loss, cost, trade_type):

    if trade_type == "long":
        return (entry - stop_loss) + cost

    elif trade_type == "short":
        return (stop_loss - entry) + cost
    
def calculate_quantity(risk_amount, risk_per_share):
    return int(risk_amount / risk_per_share)


def main():
    try:
        capital = get_number("Enter capital: ₹")
        risk = get_number("Enter risk percentage: ")

        if capital <= 0 or risk <= 0 or risk > 100:
            raise ValueError("Invalid capital or risk percentage.")

        trade_type = input("Enter trade type (long/short): ").lower()
        entry = get_number("Enter entry price: ₹")
        stop_loss = get_number("Enter stop-loss price: ₹")
        
        cost = get_number("Enter cost per share: ₹")

        if trade_type == "long" and stop_loss <= 0 or trade_type == "long" and stop_loss >= entry:
            print("Invalid stop-loss for long trade.")
            return

        if trade_type == "short" and stop_loss <= entry:
            print("Invalid stop-loss for short trade.")
            return
        
        if cost < 0:
            raise ValueError("Cost cannot be negative.")

        risk_amount = calculate_risk(capital, risk)
      

        if trade_type not in ["long", "short"]:
            print("Invalid trade type.")
            return

        risk_per_share = calculate_risk_per_share(
            entry, stop_loss, cost, trade_type
        )

        risk_quantity = calculate_quantity(
            risk_amount, risk_per_share
        )

        capital_quantity = int(capital / entry)

        quantity = min(risk_quantity, capital_quantity)

        position_value = quantity * entry
        planned_loss = quantity * risk_per_share
        remaining_capital = capital - position_value

        print("\n========== TRADE SUMMARY ==========")
        print(f"Risk budget: ₹{risk_amount:.2f}")
        print(f"Effective risk/share: ₹{risk_per_share:.2f}")
        print(f"Risk-based quantity: {risk_quantity}")
        print(f"Capital-based quantity: {capital_quantity}")
        print(f"Final quantity: {quantity} shares")
        print(f"Position value: ₹{position_value:.2f}")
        print(f"Planned loss: ₹{planned_loss:.2f}")
        print(f"Remaining capital: ₹{remaining_capital:.2f}")
        print("===================================")

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
