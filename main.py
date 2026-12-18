import tkinter as tk

from shopping_list import (
    add_item,
    remove_item,
    mark_as_purchased,
    calculate_total
)

from storage import save_list, load_list


shopping_list = []


def refresh_list():
    item_list.delete(0, tk.END)

    for item in shopping_list:
        status = "[Purchased]" if item["purchased"] else "[ ]"

        text = (
            f"{status} {item['name']} - "
            f"Qty: {item['quantity']} - "
            f"{item['category']} - "
            f"${item['price'] * item['quantity']:.2f}"
        )

        item_list.insert(tk.END, text)

    total_label.config(
        text=f"Estimated Total: ${calculate_total(shopping_list):.2f}"
    )


def add_new_item():
    name = name_entry.get()
    quantity = int(quantity_entry.get())
    category = category_entry.get()
    price = float(price_entry.get())

    add_item(shopping_list, name, quantity, category, price)

    refresh_list()

    name_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)


def delete_item():
    selected = item_list.curselection()

    if selected:
        index = selected[0]
        shopping_list.pop(index)
        refresh_list()


def purchase_item():
    selected = item_list.curselection()

    if selected:
        index = selected[0]
        shopping_list[index]["purchased"] = True
        refresh_list()


def main():
    global shopping_list

    shopping_list = load_list()

    root = tk.Tk()
    root.title("Shopping List Manager")
    root.geometry("650x550")
    root.resizable(False, False)

    title_label = tk.Label(
        root,
        text="Shopping List Manager",
        font=("Arial", 20, "bold")
    )
    title_label.pack(pady=15)

    input_frame = tk.Frame(root)
    input_frame.pack(pady=10)

    tk.Label(input_frame, text="Item Name").grid(row=0, column=0)
    tk.Label(input_frame, text="Quantity").grid(row=0, column=1)
    tk.Label(input_frame, text="Category").grid(row=0, column=2)
    tk.Label(input_frame, text="Unit Price").grid(row=0, column=3)

    global name_entry, quantity_entry, category_entry, price_entry

    name_entry = tk.Entry(input_frame, width=15)
    quantity_entry = tk.Entry(input_frame, width=10)
    category_entry = tk.Entry(input_frame, width=12)
    price_entry = tk.Entry(input_frame, width=10)

    name_entry.grid(row=1, column=0, padx=3)
    quantity_entry.grid(row=1, column=1, padx=3)
    category_entry.grid(row=1, column=2, padx=3)
    price_entry.grid(row=1, column=3, padx=3)

    add_button = tk.Button(
        root,
        text="Add Item",
        command=add_new_item
    )
    add_button.pack(pady=5)

    global item_list

    item_list = tk.Listbox(root, width=75, height=15)
    item_list.pack(pady=10)

    button_frame = tk.Frame(root)
    button_frame.pack()

    tk.Button(
        button_frame,
        text="Remove Selected",
        command=delete_item
    ).pack(side=tk.LEFT, padx=5)

    tk.Button(
        button_frame,
        text="Mark as Purchased",
        command=purchase_item
    ).pack(side=tk.LEFT, padx=5)

    global total_label

    total_label = tk.Label(
        root,
        text="Estimated Total: $0.00",
        font=("Arial", 14, "bold")
    )
    total_label.pack(pady=15)

    refresh_list()

    root.mainloop()


if __name__ == "__main__":
    main()