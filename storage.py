
import json
import math


def save_list(shopping_list, filename="shopping_list.json"):
    try:
        with open(filename, "w") as file:
            json.dump(shopping_list, file, indent=4, allow_nan=False)

        return True

    except (OSError, TypeError, ValueError):
        return False


def load_list(filename="shopping_list.json"):
    try:
        with open(filename, "r") as file:
            data = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return []

    if not isinstance(data, list):
        return []

    valid_items = []

    for item in data:
        if not isinstance(item, dict):
            continue

        name = item.get("name")
        quantity = item.get("quantity")
        price = item.get("price", 0)

        if not isinstance(name, str) or not name.strip():
            continue

        if isinstance(quantity, bool) or not isinstance(quantity, int):
            continue

        if quantity <= 0:
            continue

        if isinstance(price, bool) or not isinstance(price, (int, float)):
            continue

        try:
            if not math.isfinite(price) or price < 0:
                continue
        except (TypeError, OverflowError):
            continue

        category = item.get("category", "Other")

        if not isinstance(category, str) or not category.strip():
            category = "Other"

        status = item.get("status")

        if status not in ("To Buy", "Purchased", "Won't Buy"):
            status = (
                "Purchased" if item.get("purchased", False) is True
                else "To Buy"
            )

        valid_items.append({
            "name": name.strip(),
            "quantity": quantity,
            "category": category,
            "price": price,
            "status": status,
            "purchased": status == "Purchased"
        })

    return valid_items
