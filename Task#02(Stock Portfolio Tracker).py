# -----------------------------------------
# Stock Portfolio Tracker
# Developed by: Muhammad Mustafa
# Description:
# This program allows the user to create a
# simple stock portfolio, calculates the
# total investment value, and optionally
# saves the report to a text file.
# -----------------------------------------

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

print("=" * 45)
print("        STOCK PORTFOLIO TRACKER")
print("=" * 45)

portfolio = {}
total_investment = 0

# Ask how many different stocks the user wants to add
while True:
    try:
        number_of_stocks = int(input("\nHow many different stocks do you want to add? "))
        if number_of_stocks > 0:
            break
        else:
            print("Please enter a number greater than 0.")
    except ValueError:
        print("Invalid input! Please enter a valid number.")

# Collect stock information
for count in range(number_of_stocks):

    print(f"\nStock #{count + 1}")

    while True:
        stock_name = input("Enter Stock Symbol (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()

        if stock_name in stock_prices:
            break
        else:
            print("Sorry! This stock is not available.")

    while True:
        try:
            quantity = int(input("Enter Quantity: "))
            if quantity > 0:
                break
            else:
                print("Quantity must be greater than zero.")
        except ValueError:
            print("Please enter a valid quantity.")

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

# Display Portfolio Summary
print("\n" + "=" * 45)
print("          PORTFOLIO SUMMARY")
print("=" * 45)

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    print(f"{stock:<8} Quantity: {quantity:<4} Price: ${price:<5} Total: ${investment}")

print("-" * 45)
print(f"Total Investment Value: ${total_investment}")
print("=" * 45)

# Ask user whether to save the report
choice = input("\nDo you want to save this report? (yes/no): ").lower()

if choice == "yes":

    with open("portfolio_report.txt", "w") as file:

        file.write("STOCK PORTFOLIO REPORT\n")
        file.write("=" * 40 + "\n\n")

        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            investment = price * quantity

            file.write(
                f"{stock} | Quantity: {quantity} | Price: ${price} | Total: ${investment}\n"
            )

        file.write("\n" + "-" * 40 + "\n")
        file.write(f"Total Investment Value: ${total_investment}")

    print("\nPortfolio report saved successfully!")
    print("File Name: portfolio_report.txt")

else:
    print("\nReport was not saved.")

print("\nThank you for using the Stock Portfolio Tracker!")
