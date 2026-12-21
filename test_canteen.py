
menu = ["Sandwich", "Pizza", "Burger", "Tea", "Coffee"]
orders = []

print("COLLEGE CANTEEN")
print("\nFOOD MENU")

for item in menu:
    print(item)

n = int(input("\nEnter number of orders: "))

for i in range(n):
    order = input("Enter food name: ").title()

    if order in menu:
        orders.append(order)
    else:
        print("Item not available")

print("\nOrder Queue:", orders)

delete = input("Enter order to delete: ").title()

if delete in orders:
    orders.remove(delete)
    print("Order deleted successfully")
else:
    print("Order not found")

if len(orders) > 0:
    completed = orders.pop(0)
    print("Completed Order:", completed)
else:
    print("No order to complete")

print("Remaining Orders:", orders)
print("Thank You!")
