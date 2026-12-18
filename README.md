# Shopping List Manager

## 1. Project Overview

Shopping List Manager is a desktop application developed using Python and the Tkinter GUI toolkit. It allows users to create, manage, organise, and track shopping lists through a graphical interface.

The application provides functionality for adding and editing items, assigning categories, specifying quantities and prices, tracking purchase statuses, filtering items, and calculating estimated shopping costs.

Shopping list data is stored locally in JSON format, allowing information to persist between application sessions. A separate settings file stores user preferences.

The project was developed as a university programming assignment, with an emphasis on modular programming, graphical user interface development, data validation, file handling, and error management.

## 2. Features

### Shopping List Management

- Add new items with a name, quantity, category, and unit price.
- Edit existing item information.
- Remove items from the shopping list.
- Select items from the graphical list for further operations.

### Item Organisation

- Assign categories to shopping list items.
- Filter items by category.
- Filter items according to their purchase status.

### Purchase Tracking

Each item can have one of three statuses:

- **To Buy:** The item has not yet been purchased.
- **Purchased:** The item has been purchased.
- **Won't Buy:** The item is no longer intended for purchase.

Items are visually distinguished in the application according to their status.

### Cost Estimation

- Specify a unit price for each item.
- Calculate the total price of an item based on its quantity.
- Calculate the estimated cost of the shopping list.
- Exclude items marked as "Won't Buy" from the estimated total.

### Data Persistence

- Automatically load previously saved shopping lists when the application starts.
- Save shopping list changes when the application closes.
- Store user preferences separately from shopping list data.
- Validate loaded data to prevent malformed or incompatible records from entering the application.

### Usability

- Confirmation dialog before deleting an item.
- Option to disable future deletion confirmations.
- Keyboard shortcuts for common operations:
  - **Enter:** Add an item from the input fields.
  - **Delete:** Remove the selected item when the list is focused.
  - **Ctrl + E:** Edit the selected item.

## 3. Technologies and Requirements

### Technologies

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| Tkinter | Desktop graphical user interface |
| ttk | Themed GUI widgets, including tables and dropdowns |
| JSON | Local data and settings storage |
| Git | Version control |

### Requirements

- Python 3 installed on the system.
- Tkinter available in the Python installation.

No external Python packages, database server, or internet connection are required to run the application.

## 4. Project Structure

```text
shopping-list-manager/
│
├── main.py
├── shopping_list.py
├── storage.py
├── README.md
└── .gitignore
```

The application also generates two local files at runtime:

```text
shopping_list.json
settings.json
```

These files are created automatically when needed and are not required to be included in the Git repository.

### Module Responsibilities

| File | Responsibility |
|---|---|
| `main.py` | Creates the graphical interface and handles user interactions. |
| `shopping_list.py` | Implements shopping list operations and cost calculations. |
| `storage.py` | Handles saving, loading, and validating shopping list data. |
| `shopping_list.json` | Stores the user's shopping list. |
| `settings.json` | Stores application preferences. |

The application uses a modular structure to separate graphical interface code, shopping list operations, and file handling. This makes the code easier to understand, maintain, and extend.

## 5. Code Design and Implementation

### 5.1. Data Model

The application represents each shopping list item using a Python dictionary.

An item contains the following attributes:

| Attribute | Data Type | Description |
|---|---|---|
| `name` | String | Name of the shopping item. |
| `quantity` | Integer | Number of units required. |
| `category` | String | Category assigned to the item. |
| `price` | Number | Price of one unit. |
| `purchased` | Boolean | Indicates whether the item has been purchased. |
| `status` | String | Current purchase status. |

The `status` attribute supports three possible values: `To Buy`, `Purchased`, and `Won't Buy`.

The `purchased` Boolean attribute is retained for compatibility with earlier versions of the data model. The status field provides the more complete representation of an item's state.

Example item:

```python
{
    "name": "Milk",
    "quantity": 2,
    "category": "Dairy",
    "price": 1.5,
    "purchased": False,
    "status": "To Buy"
}
```

The application stores multiple item dictionaries in a Python list:

```python
shopping_list = []
```

This list is the main data structure used by the application. Each item can be accessed, modified, filtered, or removed independently.

### 5.2. `shopping_list.py` — Shopping List Operations

This module contains functions responsible for manipulating shopping list data.

Its purpose is to keep general shopping list operations separate from the graphical interface.

#### Item Creation

`create_item()` creates a new item using the supplied information.

It constructs a dictionary containing the item's attributes and establishes its initial purchase state.

#### Adding Items

`add_item()` adds a newly created item to the shopping list.

The function provides a reusable way to insert items without having to implement the underlying list operation directly in the graphical interface.

#### Editing Items

`edit_item()` provides functionality for updating existing item information.

This operation allows item details to be modified without removing and recreating the item.

#### Removing Items

`remove_item()` removes an item from the shopping list.

The operation is performed using the item's position in the list.

#### Purchase Tracking

`mark_as_purchased()` and `mark_as_unpurchased()` provide purchase-tracking operations.

The application also supports the additional `Won't Buy` state through its graphical interface.

#### Category Management

`get_categories()` retrieves the categories used by the shopping list.

`filter_by_category()` provides functionality for retrieving items belonging to a selected category.

#### Cost Calculation

`calculate_total()` calculates the estimated shopping cost.

For each included item, its contribution to the total is calculated using:

```text
Item Total = Unit Price × Quantity
```

The final estimated cost is the sum of these individual item totals.

Items marked as `Won't Buy` are excluded from the calculation, since they are no longer intended to be purchased.

### 5.3. `main.py` — Graphical User Interface

The main module is responsible for creating the application window, displaying information, and responding to user interactions.

It uses Tkinter for the main interface and the `ttk` module for themed widgets.

#### Application Window

The application opens a resizable desktop window with a minimum supported size.

The interface is organised into several sections:

1. **Add New Item:** Contains the input fields for item name, quantity, category, and unit price.
2. **Item Actions:** Provides buttons for adding, editing, and removing items.
3. **Filters:** Allows the displayed list to be filtered by category and purchase status.
4. **Shopping List:** Displays items in a table.
5. **Purchase Controls:** Allows the selected item's status to be changed.
6. **Cost Summary:** Displays the estimated shopping list cost.

#### Shopping List Table

The application uses a `ttk.Treeview` widget to display shopping list items.

The table contains the following columns:

- Item Name
- Quantity
- Category
- Unit Price
- Total Price
- Status

The total price displayed for each item is calculated by multiplying its unit price by its quantity.

The table also uses different row styles to make purchase statuses easier to identify:

- Purchased items are displayed in green.
- Items marked as "Won't Buy" are displayed in red.
- Items awaiting purchase are displayed in blue.

A scrollbar allows users to navigate longer shopping lists.

#### Adding Items

The `add_new_item()` function handles the item creation process from the graphical interface.

It retrieves values from the input fields, validates them, and passes the information to the shopping list operations.

The function checks that:

- The item name is not empty.
- The quantity is a valid positive integer.
- The unit price is a valid number.
- The unit price is not negative or infinite.

If the input is valid, the item is added to the shopping list, the displayed table is refreshed, and the input fields are cleared.

Invalid input produces an appropriate error message instead of allowing invalid data to enter the shopping list.

#### Editing Items

The `edit_selected_item()` function handles editing an existing item.

The user first selects an item from the table and opens the editing dialog.

The dialog is populated with the item's current information, allowing the user to modify its attributes.

The updated values are validated before being applied. The item's existing purchase status is preserved when its other information is edited.

#### Removing Items

The `delete_item()` function handles item removal.

Before deletion, the application calls `confirm_delete()` to display a confirmation dialog.

The dialog provides the option to disable future confirmation messages.

This preference is stored in `settings.json`, allowing the user's choice to persist between application sessions.

#### Changing Purchase Status

The `change_status()` function updates the selected item's purchase status.

The available states are:

- `To Buy`
- `Purchased`
- `Won't Buy`

The corresponding `purchased` Boolean value is also updated to maintain consistency with the status.

After a status change, the table is refreshed so that the displayed information and row styling reflect the new state.

#### Filtering Items

The `filter_list()` function controls which items are displayed in the table.

It supports two independent filtering criteria:

- Category
- Purchase status

The user can select either filter individually or combine both to narrow down the displayed results.

Filtering affects the displayed table rather than permanently removing items from the underlying shopping list.

The original list position is retained as the table item's identifier, allowing operations such as editing and deletion to target the correct item even when filters are active.

#### Refreshing the Interface

The `refresh_list()` function updates the graphical representation of the shopping list.

It ensures that item status information is consistent, refreshes the displayed rows, and applies the currently selected filters.

This function is called after operations that modify the shopping list so that the interface remains synchronised with the underlying data.

### 5.4. `storage.py` — Data Persistence

This module handles the application's interaction with JSON files.

Separating file operations from the graphical interface means that saving and loading logic can be maintained independently.

#### Saving Data

`save_list()` serialises the shopping list into JSON format using Python's built-in `json` module.

The data is written to `shopping_list.json` with indentation to make the file easier to read.

The function returns a Boolean result indicating whether saving was successful.

It also prevents non-standard numeric values, such as NaN and infinity, from being written into the JSON file.

#### Loading Data

`load_list()` reads the saved JSON file and converts its contents back into Python objects.

If the file does not exist or contains invalid JSON, the function returns an empty shopping list.

The function also validates the loaded data before accepting individual items.

Validation includes:

- Ensuring the root JSON structure is a list.
- Ensuring individual entries are dictionaries.
- Checking that item names are valid, non-empty strings.
- Checking that quantities are positive integers.
- Checking that prices are valid, finite, non-negative numbers.
- Providing default values for missing or invalid categories.
- Checking purchase statuses and restoring a valid status when necessary.

Invalid records are skipped instead of being loaded into the application.

The loader also supports older records that contain the `purchased` Boolean without a valid `status` value. This provides compatibility with earlier versions of the application's data format.

### 5.5. Application Settings

The application uses a separate `settings.json` file to store user preferences.

Currently, it stores the preference controlling deletion confirmation:

```json
{
    "skip_delete_confirmation": true
}
```

The `load_settings()` function reads the saved preference when the application starts.

The `save_settings()` function writes changes to the settings file.

Keeping application preferences separate from shopping list data prevents unrelated information from being mixed together.

### 5.6. Input Validation and Error Handling

Input validation is performed before user-provided information is added to or used to modify the shopping list.

This prevents common input errors, such as:

- Empty item names.
- Invalid quantity values.
- Zero or negative quantities.
- Non-numeric prices.
- Negative prices.
- Infinite or otherwise invalid numeric values.

File operations are also protected against common errors, including missing files, malformed JSON, and operating system errors.

The application uses Tkinter message boxes to communicate errors and request confirmation when appropriate.

These checks help maintain valid application data and prevent unexpected failures during normal use.

## 6. Application Workflow

The general application workflow is as follows:

1. The application starts and creates the main Tkinter window.
2. The saved shopping list is loaded from `shopping_list.json`.
3. User preferences are loaded from `settings.json`.
4. The graphical interface displays the loaded shopping list.
5. The user interacts with the application to add, edit, remove, filter, or update items.
6. The displayed list and cost summary are refreshed after relevant operations.
7. When the application closes, the shopping list is saved to the JSON file.

The following diagram illustrates the relationship between the main components:

```text
                 Application Start
                         |
                         v
                   main.py
                         |
              +----------+----------+
              |                     |
              v                     v
       storage.py              settings.json
              |
              v
       shopping_list.json
              |
              v
       Load and validate data
              |
              v
       Graphical Interface
              |
              v
       User interactions
              |
              v
       shopping_list.py
              |
              v
       Update shopping list
              |
              v
       Refresh interface
              |
              v
       Application closes
              |
              v
       Save shopping list
```

## 7. How to Install and Run

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/shopping-list-manager.git
```

### Navigate to the Project Directory

```bash
cd shopping-list-manager
```

### Run the Application

```bash
python main.py
```

On some systems, the Python executable may be named `python3`:

```bash
python3 main.py
```

No additional package installation is required if Python and Tkinter are already available.

## 8. Data Storage

The application uses local JSON files for persistence.

### Shopping List

The `shopping_list.json` file contains the shopping list as a JSON array of item objects.

An example:

```json
[
    {
        "name": "Milk",
        "quantity": 2,
        "category": "Dairy",
        "price": 1.5,
        "status": "To Buy",
        "purchased": false
    }
]
```

### Application Settings

The `settings.json` file stores application preferences separately.

Both files are managed automatically by the application. Users do not need to edit them manually.

The application does not use a remote database or transmit shopping list information to an external service.

## 9. Design Considerations

Several design decisions were made to keep the application manageable and maintainable:

- **Modularity:** GUI code, shopping list operations, and file handling are separated into different Python modules.
- **Simple data structures:** Dictionaries and lists provide a straightforward way to represent and manage shopping list items.
- **Data persistence:** JSON provides a human-readable storage format without requiring an external database.
- **Validation:** User input and loaded data are checked before being accepted.
- **Compatibility:** The data loader handles missing fields and older purchase-status representations.
- **Usability:** Filtering, visual status indicators, confirmation dialogs, and keyboard shortcuts make common operations easier to perform.
- **Maintainability:** Functions are used to separate individual responsibilities and reduce unnecessary repetition.

## 10. Limitations and Possible Future Improvements

The current implementation is designed as a lightweight, single-user desktop application.

Possible future improvements include:

- Exporting shopping lists to CSV.
- Supporting multiple shopping lists.
- Adding sorting by name, category, or price.
- Introducing budget limits and budget warnings.
- Adding more detailed shopping statistics.
- Improving the visual customisation of the interface.

These improvements are not required for the current implementation but could extend its functionality in future versions.

## 11. Conclusion

Shopping List Manager demonstrates the development of a functional desktop application using Python and Tkinter.

The project combines graphical interface development, modular programming, data structures, file handling, validation, and persistent storage in a single application.

Its implementation provides a practical example of how these concepts can be combined to create a usable desktop software solution without relying on external frameworks or database systems.