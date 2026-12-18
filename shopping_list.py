def create_item(name, quantity, category, price=0):
    item = {
        "name": name,
        "quantity": quantity,
        "category": category,
        "purchased": False,
        "price": price
    }

    return item

def add_item(shopping_list, name, quantity, category, price=0):
    item = create_item(name, quantity, category, price)
    shopping_list.append(item)

def remove_item(shopping_list, item_name):
    for item in shopping_list:
        if item["name"].lower() == item_name.lower():
            shopping_list.remove(item)
            return True

    return False


def edit_item(shopping_list, item_name, new_name, new_quantity,
              new_category, new_price=0):
    for item in shopping_list:
        if item["name"].lower() == item_name.lower():
            item["name"] = new_name
            item["quantity"] = new_quantity
            item["category"] = new_category
            item["price"] = new_price
            return True

    return False
def display_items(shopping_list):
    if not shopping_list:
        print("Your shopping list is empty.")
        return

    print("\nShopping List")
    print("-" * 40)

    for index, item in enumerate(shopping_list, start=1):
        status = "Purchased" if item["purchased"] else "Not purchased"

        print(f"{index}. {item['name']}")
        print(f"   Quantity: {item['quantity']}")
        print(f"   Category: {item['category']}")
        print(f"   Status: {status}")
        print(f"Price per unit: {item['price']}")
        print(f"Total price: {item['price'] * item['quantity']}")
        print("-" * 40)

def mark_as_purchased(shopping_list, item_name):
    for item in shopping_list:
        if item["name"].lower() == item_name.lower():
            item["purchased"] = True
            return True

    return False

def mark_as_unpurchased(shopping_list, item_name):
    for item in shopping_list:
        if item["name"].lower() == item_name.lower():
            item["purchased"] = False
            return True

    return False

def get_categories(shopping_list):
    categories = []

    for item in shopping_list:
        if item["category"] not in categories:
            categories.append(item["category"])

    return categories


def filter_by_category(shopping_list, category):
    filtered_items = []

    for item in shopping_list:
        if item["category"].lower() == category.lower():
            filtered_items.append(item)

    return filtered_items


def calculate_total(shopping_list):
    total = 0

    for item in shopping_list:
        if item.get("status", "To Buy") != "Won't Buy":
            total += item.get("price", 0) * item["quantity"]

    return total