import csv

# Step 1: Create dictionaries to store results for each warehouse.
shipped_revenue = {}
pending_orders = {}
cancelled_count = 0


# Step 2: Read the orders from the CSV file and group the results.
def read_orders(filename):
    global cancelled_count

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for order in reader:
            warehouse = order["warehouse"].strip()
            status = order["status"].strip().capitalize()

            # Step 3: Make sure every warehouse appears in both summaries.
            shipped_revenue.setdefault(warehouse, 0)
            pending_orders.setdefault(warehouse, 0)

            # Step 4: Add shipped order revenue for the warehouse.
            if status == "Shipped":
                quantity = int(order["quantity"])
                unit_price = float(order["unit_price"])
                revenue = quantity * unit_price
                shipped_revenue[warehouse] = (
                    shipped_revenue.get(warehouse, 0) + revenue
                )

            # Step 5: Count pending orders for the warehouse.
            elif status == "Pending":
                pending_orders[warehouse] = (
                    pending_orders.get(warehouse, 0) + 1
                )

            # Step 6: Count cancelled orders.
            elif status == "Cancelled":
                cancelled_count += 1


# Step 7: Find the warehouse with the most pending orders.
def find_most_pending():
    if not pending_orders:
        return "None", 0

    warehouse = max(
        pending_orders,
        key=pending_orders.get
    )
    return warehouse, pending_orders[warehouse]


# Step 8: Calculate the total shipped revenue.
def calculate_total():
    return sum(shipped_revenue.values())


# Step 9: Build the summary lines in the required order.
def create_summary():
    lines = ["Shipped revenue by warehouse:"]

    for warehouse in sorted(shipped_revenue):
        revenue = shipped_revenue[warehouse]
        lines.append(f"{warehouse}: Rs {revenue:g}")

    warehouse, count = find_most_pending()
    lines.append(f"Orders cancelled: {cancelled_count}")
    lines.append(
        f"Warehouse with most pending orders: {warehouse} ({count})"
    )
    lines.append(f"Total shipped revenue: Rs {calculate_total():g}")

    return lines


# Step 10: Save the summary to a text file.
def save_summary(lines):
    with open("summary.txt", "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")


# Step 11: Run the report and print the summary.
def main():
    read_orders("orders.csv")
    summary = create_summary()

    for line in summary:
        print(line)

    save_summary(summary)


# Step 12: Start the program when this file is run.
if __name__ == "__main__":
    main()
