import pandas as pd
import matplotlib.pyplot as plt
import os

FILE = "stocks.csv"
OUTPUT = "output"

os.makedirs(OUTPUT, exist_ok=True)


# Load stock data
def load_data():
    if os.path.exists(FILE):
        return pd.read_csv(FILE)

    return pd.DataFrame(columns=[
        "Stock Name",
        "Quantity",
        "Purchase Price",
        "Current Price"
    ])


# Add stock details
def add_stock():

    print("\n--- ADD STOCK ---")

    name = input("Enter stock name: ")
    quantity = int(input("Enter quantity: "))
    purchase = float(input("Enter purchase price: "))
    current = float(input("Enter current price: "))

    if not name.strip() or quantity <= 0 or purchase < 0 or current < 0:
        print("Please enter valid details.")
        return

    df = load_data()

    new_stock = pd.DataFrame([{
        "Stock Name": name,
        "Quantity": quantity,
        "Purchase Price": purchase,
        "Current Price": current
    }])

    df = pd.concat([df, new_stock], ignore_index=True)

    df.to_csv(FILE, index=False)

    print("Stock added successfully!")


# View stocks
def view_stocks():

    df = load_data()

    print("\n--- STOCK DETAILS ---")

    if df.empty:
        print("No stock records found.")
    else:
        print(df.to_string(index=False))


# Analyze portfolio
def analyze_portfolio():

    df = load_data()

    if df.empty:
        print("No stock data available.")
        return

    df["Investment"] = (
        df["Quantity"] * df["Purchase Price"]
    )

    df["Current Value"] = (
        df["Quantity"] * df["Current Price"]
    )

    df["Profit/Loss"] = (
        df["Current Value"] - df["Investment"]
    )

    print("\n--- PORTFOLIO ANALYSIS ---")

    print("Total Investment:",
          df["Investment"].sum())

    print("Current Portfolio Value:",
          df["Current Value"].sum())

    print("Total Profit/Loss:",
          df["Profit/Loss"].sum())

    print("\nIndividual Stock Analysis:")

    print(df[[
        "Stock Name",
        "Investment",
        "Current Value",
        "Profit/Loss"
    ]].to_string(index=False))


# Generate charts
def generate_charts():

    df = load_data()

    if df.empty:
        print("No data available for charts.")
        return

    df["Investment"] = (
        df["Quantity"] * df["Purchase Price"]
    )

    df["Current Value"] = (
        df["Quantity"] * df["Current Price"]
    )

    df["Profit/Loss"] = (
        df["Current Value"] - df["Investment"]
    )

    # Pie Chart
    plt.figure(figsize=(8, 6))

    plt.pie(
        df["Investment"],
        labels=df["Stock Name"],
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Stock Investment Distribution")

    plt.savefig(
        f"{OUTPUT}/investment_pie_chart.png"
    )

    plt.show()
    plt.close()

    # Bar Chart
    plt.figure(figsize=(8, 6))

    plt.bar(
        df["Stock Name"],
        df["Profit/Loss"]
    )

    plt.axhline(0)

    plt.title("Stock Profit and Loss Analysis")
    plt.xlabel("Stock Name")
    plt.ylabel("Profit / Loss")

    plt.tight_layout()

    plt.savefig(
        f"{OUTPUT}/profit_loss_bar_chart.png"
    )

    plt.show()
    plt.close()

    print("Charts generated successfully!")


# Main menu
while True:

    print("\n===== STOCK PORTFOLIO TRACKER =====")

    print("1. Add Stock")
    print("2. View Stocks")
    print("3. Analyze Portfolio")
    print("4. Generate Charts")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_stock()

    elif choice == "2":
        view_stocks()

    elif choice == "3":
        analyze_portfolio()

    elif choice == "4":
        generate_charts()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")