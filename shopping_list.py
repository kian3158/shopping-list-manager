def create_item(name, quantity, category):
    item = {
        "name": name,
        "quantity": quantity,
        "category": category,
        "purchased": False
    }

    return item


def add_item(shopping_list, name, quantity, category):
    item = create_item(name, quantity, category)
    shopping_list.append(item)


def remove_item(shopping_list, item_name):
    for item in shopping_list:
        if item["name"].lower() == item_name.lower():
            shopping_list.remove(item)
            return True

    return False


def edit_item(shopping_list, item_name, new_name, new_quantity, new_category):
    for item in shopping_list:
        if item["name"].lower() == item_name.lower():
            item["name"] = new_name
            item["quantity"] = new_quantity
            item["category"] = new_category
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