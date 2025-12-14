# -----------------------------------
# OOP Based Simple Stock Tracker
# -----------------------------------

class StockTracker:
    def __init__(self):
        # Hardcoded stock prices
        self.stock_prices = {
            "AAPL": 180,
            "TSLA": 250,
            "GOOGL": 140,
            "MSFT": 330
        }

        # Store investments
        self.investments = []
        self.total_investment = 0

    # Show menu
    def show_menu(self):
        print("\n📈 SIMPLE STOCK TRACKER MENU")
        print("1. View Available Stocks")
        print("2. Add Stock Investment")
        print("3. View Investment Summary")
        print("4. Save Result to File")
        print("5. Exit")

    # View stocks
    def view_stocks(self):
        print("\nAvailable Stocks & Prices:")
        for stock, price in self.stock_prices.items():
            print(f"{stock} : {price}")

    # Add investment
    def add_investment(self):
        stock = input("Enter stock name: ").upper()

        if stock not in self.stock_prices:
            print("❌ Stock not found!")
            return

        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("❌ Quantity must be a number")
            return

        price = self.stock_prices[stock]
        value = quantity * price

        self.investments.append({
            "stock": stock,
            "quantity": quantity,
            "price": price,
            "value": value
        })

        self.total_investment += value
        print(f"✔ Investment Added: {stock} → {value}")

    # View summary
    def view_summary(self):
        if not self.investments:
            print("\nNo investments added yet.")
            return

        print("\n📊 Investment Summary")
        for inv in self.investments:
            print(
                f"{inv['stock']} | Qty: {inv['quantity']} | "
                f"Price: {inv['price']} | Value: {inv['value']}"
            )

        print(f"\n💰 Total Investment: {self.total_investment}")

    # Save to file
    def save_to_file(self):
        if not self.investments:
            print("No data to save.")
            return

        with open("investment.txt", "w") as file:
            file.write("Stock Investment Summary\n\n")
            for inv in self.investments:
                file.write(
                    f"{inv['stock']} | Qty: {inv['quantity']} | "
                    f"Price: {inv['price']} | Value: {inv['value']}\n"
                )
            file.write(f"\nTotal Investment: {self.total_investment}")

        print("✅ Data saved to investment.txt")

    # Run program
    def run(self):
        while True:
            self.show_menu()
            choice = input("Enter your choice (1-5): ")

            if choice == "1":
                self.view_stocks()
            elif choice == "2":
                self.add_investment()
            elif choice == "3":
                self.view_summary()
            elif choice == "4":
                self.save_to_file()
            elif choice == "5":
                print("👋 Exiting program. Thank you!")
                break
            else:
                print("❌ Invalid choice! Try again.")


# Main Execution
if __name__ == "__main__":
    tracker = StockTracker()
    tracker.run()
