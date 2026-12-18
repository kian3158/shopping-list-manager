import math
import json

import tkinter as tk
from tkinter import messagebox, ttk

from pathlib import Path

from shopping_list import add_item, calculate_total
from storage import save_list, load_list


shopping_list = []

skip_delete_confirmation = False

SETTINGS_FILE = Path(__file__).with_name("settings.json")


def load_settings():
    try:
        with open(SETTINGS_FILE, "r") as file:
            settings = json.load(file)

        if not isinstance(settings, dict):
            return False

        return settings.get("skip_delete_confirmation") is True

    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return False


def save_settings(skip_confirmation):
    settings = {
        "skip_delete_confirmation": skip_confirmation
    }

    try:
        with open(SETTINGS_FILE, "w") as file:
            json.dump(settings, file, indent=4)

        return True

    except OSError:
        return False

    
def refresh_list():
    for item in shopping_list:
        if "status" not in item:
            item["status"] = (
                "Purchased" if item.get("purchased", False) else "To Buy"
            )

        item["purchased"] = item["status"] == "Purchased"

    filter_list()


def filter_list():
    selected_category = category_filter.get()
    selected_status = status_filter.get()

    for row in item_list.get_children():
        item_list.delete(row)

    for index, item in enumerate(shopping_list):
        item_category = item.get("category", "Other")
        item_status = item.get(
            "status",
            "Purchased" if item.get("purchased", False) else "To Buy"
        )

        if selected_category != "All" and item_category != selected_category:
            continue

        if selected_status != "All" and item_status != selected_status:
            continue

        price = item.get("price", 0)
        item_total = price * item["quantity"]

        item_list.insert(
            "",
            tk.END,
            iid=str(index),
            values=(
                item["name"],
                item["quantity"],
                item_category,
                f"${price:.2f}",
                f"${item_total:.2f}",
                item_status
            ),
            tags=(item_status,)
        )

    total_label.config(
        text=f"Estimated Total: ${calculate_total(shopping_list):.2f}"
    )


def add_new_item():
    name = name_entry.get().strip()
    quantity_text = quantity_entry.get().strip()
    category = category_dropdown.get()
    price_text = price_entry.get().strip()

    if not name or not quantity_text or not category or not price_text:
        messagebox.showerror(
            "Input Error",
            "Please fill in all fields."
        )
        return

    try:
        quantity = int(quantity_text)
        price = float(price_text)

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Quantity must be a whole number and price must be numeric."
        )
        return

    if quantity <= 0:
        messagebox.showerror(
            "Input Error",
            "Quantity must be greater than zero."
        )
        return

    if not math.isfinite(price) or price < 0:
        messagebox.showerror(
            "Input Error",
            "Price cannot be negative."
        )
        return

    add_item(shopping_list, name, quantity, category, price)

    refresh_list()

    name_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)

    name_entry.focus()


def get_selected_index():
    selected = item_list.selection()

    if not selected:
        messagebox.showwarning(
            "Selection Error",
            "Please select an item first."
        )
        return None

    return int(selected[0])


def change_status(new_status):
    index = get_selected_index()

    if index is None:
        return

    shopping_list[index]["status"] = new_status
    shopping_list[index]["purchased"] = new_status == "Purchased"

    refresh_list()

    if item_list.exists(str(index)):
        item_list.selection_set(str(index))


def confirm_delete(item_name):
    global skip_delete_confirmation

    if skip_delete_confirmation:
        return True

    dialog = tk.Toplevel(root)
    dialog.title("Confirm Deletion")
    dialog.geometry("370x180")
    dialog.resizable(False, False)
    dialog.transient(root)
    dialog.grab_set()

    result = {"confirmed": False}

    tk.Label(
        dialog,
        text=f"Are you sure you want to remove '{item_name}'?",
        font=("Arial", 10),
        wraplength=330
    ).pack(pady=(20, 12))

    dont_ask_var = tk.BooleanVar(value=False)

    ttk.Checkbutton(
        dialog,
        text="Don't ask me again",
        variable=dont_ask_var
    ).pack(pady=5)

    button_frame = tk.Frame(dialog)
    button_frame.pack(pady=12)

    def confirm():
        result["confirmed"] = True

        if dont_ask_var.get():
            if save_settings(True):
                skip_delete_confirmation = True
            else:
                messagebox.showwarning(
                    "Settings Error",
                    "Could not save this preference.",
                    parent=dialog
                )

        dialog.destroy()

    def cancel():
        dialog.destroy()

    ttk.Button(
        button_frame,
        text="Delete",
        command=confirm,
        width=12
    ).pack(side=tk.LEFT, padx=5)

    ttk.Button(
        button_frame,
        text="Cancel",
        command=cancel,
        width=12
    ).pack(side=tk.LEFT, padx=5)

    dialog.protocol("WM_DELETE_WINDOW", cancel)

    dialog.wait_window()

    return result["confirmed"]


def delete_item():
    index = get_selected_index()

    if index is None:
        return

    item_name = shopping_list[index]["name"]

    if not confirm_delete(item_name):
        return

    shopping_list.pop(index)
    refresh_list()


def edit_selected_item():
    index = get_selected_index()

    if index is None:
        return

    item = shopping_list[index]

    edit_window = tk.Toplevel(root)
    edit_window.title("Edit Item")
    edit_window.geometry("400x320")
    edit_window.resizable(False, False)
    edit_window.transient(root)
    edit_window.grab_set()

    frame = tk.Frame(edit_window, padx=20, pady=20)
    frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(
        frame,
        text="Edit Item Details",
        font=("Arial", 15, "bold")
    ).grid(row=0, column=0, columnspan=2, pady=(0, 15))

    # Item name
    tk.Label(frame, text="Item Name").grid(
        row=1, column=0, sticky="w", pady=5
    )

    edit_name = ttk.Entry(frame, width=25)
    edit_name.grid(row=1, column=1, pady=5)
    edit_name.insert(0, item["name"])

    # Quantity
    tk.Label(frame, text="Quantity").grid(
        row=2, column=0, sticky="w", pady=5
    )

    edit_quantity = ttk.Entry(frame, width=25)
    edit_quantity.grid(row=2, column=1, pady=5)
    edit_quantity.insert(0, str(item["quantity"]))

    # Category
    tk.Label(frame, text="Category").grid(
        row=3, column=0, sticky="w", pady=5
    )

    categories = [
        "Food",
        "Drinks",
        "Dairy",
        "Bakery",
        "Household",
        "Personal Care",
        "Other"
    ]

    edit_category = ttk.Combobox(
        frame,
        values=categories,
        width=22,
        state="readonly"
    )
    edit_category.grid(row=3, column=1, pady=5)
    edit_category.set(item["category"])

    # Price
    tk.Label(frame, text="Unit Price").grid(
        row=4, column=0, sticky="w", pady=5
    )

    edit_price = ttk.Entry(frame, width=25)
    edit_price.grid(row=4, column=1, pady=5)
    edit_price.insert(0, str(item.get("price", 0)))

    def save_changes():
        new_name = edit_name.get().strip()
        quantity_text = edit_quantity.get().strip()
        new_category = edit_category.get()
        price_text = edit_price.get().strip()

        if not new_name or not quantity_text or not new_category or not price_text:
            messagebox.showerror(
                "Input Error",
                "Please fill in all fields.",
                parent=edit_window
            )
            return

        try:
            new_quantity = int(quantity_text)
            new_price = float(price_text)

        except ValueError:
            messagebox.showerror(
                "Input Error",
                "Quantity must be a whole number and price must be numeric.",
                parent=edit_window
            )
            return

        if new_quantity <= 0:
            messagebox.showerror(
                "Input Error",
                "Quantity must be greater than zero.",
                parent=edit_window
            )
            return

        if not math.isfinite(new_price) or new_price < 0:
            messagebox.showerror(
                "Input Error",
                "Price cannot be negative.",
                parent=edit_window
            )
            return

        item["name"] = new_name
        item["quantity"] = new_quantity
        item["category"] = new_category
        item["price"] = new_price

        refresh_list()

        if item_list.exists(str(index)):
            item_list.selection_set(str(index))

        edit_window.destroy()

    ttk.Button(
        frame,
        text="Save Changes",
        command=save_changes
    ).grid(row=5, column=0, columnspan=2, pady=20)

    edit_name.focus()


def close_application():
    if save_list(shopping_list):
        root.destroy()
    else:
        messagebox.showerror(
            "Save Error",
            "Could not save the shopping list. "
            "Please check file permissions and try again."
        )


def main():
    global shopping_list, root
    global name_entry, quantity_entry, category_dropdown, price_entry
    global item_list, total_label
    global category_filter, status_filter
    global skip_delete_confirmation

    shopping_list = load_list()

    skip_delete_confirmation = load_settings()

    root = tk.Tk()
    root.title("Shopping List Manager")
    root.geometry("900x700")
    root.minsize(800, 620)

    root.protocol("WM_DELETE_WINDOW", close_application)

    # Styling
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Treeview",
        font=("Arial", 10),
        rowheight=30
    )

    style.configure(
        "Treeview.Heading",
        font=("Arial", 10, "bold"),
        padding=8
    )

    style.configure(
        "TButton",
        font=("Arial", 10, "bold"),
        padding=7
    )

    style.configure(
        "Purchased.TButton",
        background="#d9ead3",
        foreground="#274e13"
    )

    style.configure(
        "Won'tBuy.TButton",
        background="#f4cccc",
        foreground="#990000"
    )

    style.configure(
        "ToBuy.TButton",
        background="#cfe2f3",
        foreground="#073763"
    )

    # Main layout
    main_frame = tk.Frame(root, padx=20, pady=15)
    main_frame.pack(fill=tk.BOTH, expand=True)

    main_frame.columnconfigure(0, weight=1)
    main_frame.rowconfigure(4, weight=1)

    # Title
    title_label = tk.Label(
        main_frame,
        text="Shopping List Manager",
        font=("Arial", 22, "bold")
    )
    title_label.grid(row=0, column=0, pady=(5, 18))

    # Input section
    input_frame = tk.LabelFrame(
        main_frame,
        text="Add New Item",
        font=("Arial", 11, "bold"),
        padx=10,
        pady=10
    )
    input_frame.grid(row=1, column=0, sticky="ew", pady=5)

    labels = ["Item Name", "Quantity", "Category", "Unit Price"]

    for column, label in enumerate(labels):
        tk.Label(input_frame, text=label).grid(
            row=0, column=column, sticky="w", padx=5
        )

    name_entry = ttk.Entry(input_frame, width=22)
    quantity_entry = ttk.Entry(input_frame, width=12)

    categories = [
        "Food",
        "Drinks",
        "Dairy",
        "Bakery",
        "Household",
        "Personal Care",
        "Other"
    ]

    category_dropdown = ttk.Combobox(
        input_frame,
        values=categories,
        width=16,
        state="readonly"
    )
    category_dropdown.set("Food")

    price_entry = ttk.Entry(input_frame, width=14)

    name_entry.grid(row=1, column=0, padx=5, pady=8)
    quantity_entry.grid(row=1, column=1, padx=5, pady=8)
    category_dropdown.grid(row=1, column=2, padx=5, pady=8)
    price_entry.grid(row=1, column=3, padx=5, pady=8)

    for column in range(4):
        input_frame.columnconfigure(column, weight=1)

    # Add, edit and remove buttons
    main_actions = tk.Frame(main_frame)
    main_actions.grid(row=2, column=0, pady=10)

    ttk.Button(
        main_actions,
        text="+ Add Item",
        command=add_new_item,
        width=22
    ).pack(side=tk.LEFT, padx=6)

    ttk.Button(
        main_actions,
        text="Edit Selected",
        command=edit_selected_item,
        width=22
    ).pack(side=tk.LEFT, padx=6)

    ttk.Button(
        main_actions,
        text="Remove Selected",
        command=delete_item,
        width=22
    ).pack(side=tk.LEFT, padx=6)

    # Filter section
    filter_frame = tk.LabelFrame(
        main_frame,
        text="Filter Shopping List",
        font=("Arial", 10, "bold"),
        padx=10,
        pady=8
    )
    filter_frame.grid(row=3, column=0, sticky="ew", pady=5)

    tk.Label(
        filter_frame,
        text="Category:"
    ).pack(side=tk.LEFT, padx=(5, 8))

    category_filter = ttk.Combobox(
        filter_frame,
        values=["All"] + categories,
        width=18,
        state="readonly"
    )
    category_filter.set("All")
    category_filter.pack(side=tk.LEFT, padx=5)
    category_filter.bind("<<ComboboxSelected>>", lambda event: filter_list())

    tk.Label(
        filter_frame,
        text="Status:"
    ).pack(side=tk.LEFT, padx=(20, 8))

    status_filter = ttk.Combobox(
        filter_frame,
        values=["All", "To Buy", "Purchased", "Won't Buy"],
        width=18,
        state="readonly"
    )
    status_filter.set("All")
    status_filter.pack(side=tk.LEFT, padx=5)
    status_filter.bind("<<ComboboxSelected>>", lambda event: filter_list())

    # Shopping list
    list_frame = tk.LabelFrame(
        main_frame,
        text="Your Shopping List",
        font=("Arial", 11, "bold"),
        padx=10,
        pady=10
    )
    list_frame.grid(row=4, column=0, sticky="nsew", pady=5)

    list_frame.columnconfigure(0, weight=1)
    list_frame.rowconfigure(0, weight=1)

    columns = (
        "name",
        "quantity",
        "category",
        "price",
        "total",
        "status"
    )

    item_list = ttk.Treeview(
        list_frame,
        columns=columns,
        show="headings",
        selectmode="browse",
        height=8
    )

    headings = {
        "name": "Item Name",
        "quantity": "Quantity",
        "category": "Category",
        "price": "Unit Price",
        "total": "Total Price",
        "status": "Status"
    }

    for column, heading in headings.items():
        item_list.heading(column, text=heading)

    item_list.column("name", width=190, anchor=tk.W)
    item_list.column("quantity", width=80, anchor=tk.CENTER)
    item_list.column("category", width=130, anchor=tk.CENTER)
    item_list.column("price", width=110, anchor=tk.CENTER)
    item_list.column("total", width=110, anchor=tk.CENTER)
    item_list.column("status", width=120, anchor=tk.CENTER)

    # Row colors
    item_list.tag_configure(
        "Purchased",
        background="#d9ead3",
        foreground="#274e13"
    )

    item_list.tag_configure(
        "Won't Buy",
        background="#f4cccc",
        foreground="#990000"
    )

    item_list.tag_configure(
        "To Buy",
        background="#cfe2f3",
        foreground="#073763"
    )

    scrollbar = ttk.Scrollbar(
        list_frame,
        orient=tk.VERTICAL,
        command=item_list.yview
    )

    item_list.configure(yscrollcommand=scrollbar.set)

    item_list.grid(row=0, column=0, sticky="nsew")
    scrollbar.grid(row=0, column=1, sticky="ns")

    # Status buttons
    status_frame = tk.Frame(main_frame)
    status_frame.grid(row=5, column=0, sticky="ew", pady=10)

    for column in range(3):
        status_frame.columnconfigure(column, weight=1)

    ttk.Button(
        status_frame,
        text="✓ Purchased",
        style="Purchased.TButton",
        command=lambda: change_status("Purchased")
    ).grid(row=0, column=0, sticky="ew", padx=5)

    ttk.Button(
        status_frame,
        text="✕ Won't Buy",
        style="Won'tBuy.TButton",
        command=lambda: change_status("Won't Buy")
    ).grid(row=0, column=1, sticky="ew", padx=5)

    ttk.Button(
        status_frame,
        text="↺ To Buy",
        style="ToBuy.TButton",
        command=lambda: change_status("To Buy")
    ).grid(row=0, column=2, sticky="ew", padx=5)

    # Estimated total
    total_frame = tk.LabelFrame(
        main_frame,
        text="Cost Summary",
        font=("Arial", 10, "bold"),
        padx=10,
        pady=8
    )
    total_frame.grid(row=6, column=0, sticky="ew", pady=(5, 0))

    total_label = tk.Label(
        total_frame,
        text="Estimated Total: $0.00",
        font=("Arial", 17, "bold")
    )
    total_label.pack()

    # Keyboard shortcuts

    price_entry.bind("<Return>", lambda event: add_new_item())
    item_list.bind("<Delete>", lambda event: delete_item())
    root.bind_all("<Control-e>", lambda event: edit_selected_item())

    refresh_list()

    root.mainloop()


if __name__ == "__main__":
    main()
