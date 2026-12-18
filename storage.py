import json


def save_list(shopping_list, filename="shopping_list.json"):
    with open(filename, "w") as file:
        json.dump(shopping_list, file, indent=4)


def load_list(filename="shopping_list.json"):
    try:
        with open(filename, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []