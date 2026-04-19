# Stock Portfolio Tracker
# A simple tool to calculate total investment value based on stock quantity

import csv
import os
from datetime import datetime

# --- Hardcoded stock prices (you can update these anytime) ---
STOCK_PRICES = {
    "AAPL":  188,   # Apple
    "TSLA":  250,   # Tesla
    "GOOGL": 175,   # Alphabet (Google)
    "MSFT":  415,   # Microsoft
    "AMZN":  185,   # Amazon
    "META":  505,   # Meta (Facebook)
    "NFLX":  630,   # Netflix
    "NVDA":  870,   # NVIDIA
    "RELIANCE": 2900,  # Reliance Industries (NSE)
    "TCS":   3800,  # Tata Consultancy Services
    "INFY":  1450,  # Infosys
}

def show_available_stocks():
    """Print all available stocks with their current prices."""
    print("\n" + "=" * 45)
    print("       AVAILABLE STOCKS & PRICES")
    print("=" * 45)
    print(f"  {'Symbol':<10} {'Company / Note':<20} {'Price (₹/$)'}")
    print("-" * 45)

    labels = {
        "AAPL":  "Apple",
        "TSLA":  "Tesla",
        "GOOGL": "Alphabet",
        "MSFT":  "Microsoft",
        "AMZN":  "Amazon",
        "META":  "Meta",
        "NFLX":  "Netflix",
        "NVDA":  "NVIDIA",
        "RELIANCE": "Reliance Ind.",
        "TCS":   "TCS",
        "INFY":  "Infosys",
    }

    for symbol, price in STOCK_PRICES.items():
        name = labels.get(symbol, "")
        print(f"  {symbol:<10} {name:<20} {price}")
    print("=" * 45)

def get_portfolio_from_user():
    """Ask the user to enter stock names and quantities."""
    portfolio = {}

    print("\nEnter your stock holdings below.")
    print("Type 'done' when you are finished.\n")

    while True:
        stock = input("  Stock symbol (or 'done'): ").strip().upper()

        if stock == "DONE":
            break

        if stock == "":
            print("  ⚠  Please enter a valid symbol.")
            continue

        if stock not in STOCK_PRICES:
            print(f"  ⚠  '{stock}' is not in our price list. Try one from the table above.")
            continue

        qty_input = input(f"  Quantity of {stock}: ").strip()

        # make sure the quantity is a positive number
        try:
            qty = int(qty_input)
            if qty <= 0:
                print("  ⚠  Quantity must be greater than zero.")
                continue
        except ValueError:
            print("  ⚠  Please enter a whole number.")
            continue

        # if the same stock is entered again, add the quantities together
        if stock in portfolio:
            portfolio[stock] += qty
            print(f"  ✓  Updated {stock} to {portfolio[stock]} shares.")
        else:
            portfolio[stock] = qty
            print(f"  ✓  Added {stock} × {qty}")

    return portfolio

def calculate_totals(portfolio):
    """Return a list of (symbol, qty, price, value) and the grand total."""
    rows = []
    grand_total = 0

    for symbol, qty in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = qty * price
        grand_total += value
        rows.append((symbol, qty, price, value))

    return rows, grand_total

def display_summary(rows, grand_total):
    """Print a nicely formatted portfolio summary."""
    print("\n" + "=" * 55)
    print("              YOUR PORTFOLIO SUMMARY")
    print("=" * 55)
    print(f"  {'Stock':<8} {'Qty':>6}  {'Price':>10}  {'Total Value':>12}")
    print("-" * 55)

    for symbol, qty, price, value in rows:
        print(f"  {symbol:<8} {qty:>6}  {price:>10,}  {value:>12,}")

    print("-" * 55)
    print(f"  {'GRAND TOTAL':<30}  {grand_total:>12,}")
    print("=" * 55)

def save_to_txt(rows, grand_total):
    """Save the portfolio summary to a .txt file."""
    filename = f"portfolio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    filepath = os.path.join(os.getcwd(), filename)

    with open(filepath, "w") as f:
        f.write("STOCK PORTFOLIO SUMMARY\n")
        f.write(f"Generated on: {datetime.now().strftime('%d %b %Y, %I:%M %p')}\n")
        f.write("=" * 55 + "\n")
        f.write(f"  {'Stock':<8} {'Qty':>6}  {'Price':>10}  {'Total Value':>12}\n")
        f.write("-" * 55 + "\n")

        for symbol, qty, price, value in rows:
            f.write(f"  {symbol:<8} {qty:>6}  {price:>10,}  {value:>12,}\n")

        f.write("-" * 55 + "\n")
        f.write(f"  GRAND TOTAL: {grand_total:,}\n")
        f.write("=" * 55 + "\n")

    print(f"\n  ✓  Saved as: {filename}")

def save_to_csv(rows, grand_total):
    """Save the portfolio summary to a .csv file."""
    filename = f"portfolio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    filepath = os.path.join(os.getcwd(), filename)

    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock Symbol", "Quantity", "Price Per Share", "Total Value"])

        for symbol, qty, price, value in rows:
            writer.writerow([symbol, qty, price, value])

        writer.writerow([])  # blank separator row
        writer.writerow(["GRAND TOTAL", "", "", grand_total])

    print(f"  ✓  Saved as: {filename}")

def ask_to_save(rows, grand_total):
    """Ask the user if they want to save the results."""
    print("\nWould you like to save this summary?")
    print("  1. Save as .txt")
    print("  2. Save as .csv")
    print("  3. Save both")
    print("  4. No thanks")

    choice = input("\n  Your choice (1/2/3/4): ").strip()

    if choice == "1":
        save_to_txt(rows, grand_total)
    elif choice == "2":
        save_to_csv(rows, grand_total)
    elif choice == "3":
        save_to_txt(rows, grand_total)
        save_to_csv(rows, grand_total)
    else:
        print("  No file saved.")

# ── Main program ──────────────────────────────────────────

def main():
    print("\n╔══════════════════════════════════════╗")
    print("║     STOCK PORTFOLIO TRACKER  📈      ║")
    print("╚══════════════════════════════════════╝")

    show_available_stocks()

    portfolio = get_portfolio_from_user()

    if not portfolio:
        print("\n  You didn't enter any stocks. Exiting.")
        return

    rows, grand_total = calculate_totals(portfolio)
    display_summary(rows, grand_total)
    ask_to_save(rows, grand_total)

    print("\n  Thank you for using Stock Portfolio Tracker. Goodbye!\n")

if __name__ == "__main__":
    main()