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