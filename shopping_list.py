def create_item(name, quantity, category):
    item = {
        "name": name,
        "quantity": quantity,
        "category": category,
        "purchased": False
    }

    return item