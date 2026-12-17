prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "MSFT": 330, "AMZN": 150}

portfolio = {}
total = 0

print("Available stocks:", ", ".join(prices.keys()))
print("Type 'done' to finish.\n")

while True:
    name = input("Enter stock symbol: ").upper()
    if name == "DONE":
        break
    if name not in prices:
        print("Stock not in list!")
        continue

    qty = int(input(f"Enter quantity for {name}: "))
    portfolio[name] = portfolio.get(name, 0) + qty

print("\n--- Portfolio ---")
for stock, qty in portfolio.items():
    value = prices[stock] * qty
    total += value
    print(f"{stock}: {qty} x ${prices[stock]} = ${value}")

print(f"\nTotal Investment: ${total}")

with open("portfolio.txt", "w") as f:
    f.write("Stock Portfolio\n")
    for stock, qty in portfolio.items():
        f.write(f"{stock}: {qty} x ${prices[stock]} = ${prices[stock]*qty}\n")
    f.write(f"\nTotal Investment: ${total}\n")

print("Saved to portfolio.txt")