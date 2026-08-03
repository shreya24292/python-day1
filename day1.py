user = {
    "name": "Shreya",
    "address": {
        "city": "Nagpur",
    },
    "orders": [
        {
            "order_id": "ORD-101",
            "item_name": "Watch",
            "price": 599,
            "quantity": 1,
            "status": "Delivered"
        },
        {
            "order_id": "ORD-102",
            "item_name": "Shoes",
            "price": 750,
            "quantity": 1,
            "status": "Delivered"
        },
        {
            "order_id": "ORD-103",
            "item_name": "Jeans",
            "price": 899,
            "quantity": 1,
            "status": "Delivered"
        }
    ]
}

total_spend = 0
for order in user["orders"]:
    total_spend += order["price"] * order["quantity"]
print("Total Spend: ₹", total_spend)

costliest = user["orders"][2]
for order in user["orders"]:
    if order["price"] > costliest["price"]:
        costliest = order
print("Costliest Order:")
print(costliest)

print("\nOrders:")
for order in user["orders"]:
    print(f"{order['item_name']} | ₹{order['price']}")

def create_order(order_id, item_name, price, quantity, status):
    return {
        "order_id": order_id,
        "item_name": item_name,
        "price": price,
        "quantity": quantity,
        "status": status
    }

def get_user_total(user):
    total = 0
    for order in user["orders"]:
        total += order["price"] * order["quantity"]
    return total

new_order = create_order(
    "ORD-104",
    "Earpods",
    1500,
    1,
    "Delivered"
)

user["orders"].append(new_order)

print("\nAfter Adding New Order")
print("Updated Total Spend: ₹", get_user_total(user))