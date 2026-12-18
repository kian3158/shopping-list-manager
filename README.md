# Shopping List Manager

A simple desktop shopping list application developed using Python and Tkinter.

<img src="screenshots/image.png" width="700">

## Features

- Add, edit, and remove shopping list items.
- Set item quantities, categories, and prices.
- Track items as To Buy, Purchased, or Won't Buy.
- Filter items by category and status.
- Calculate the estimated total shopping cost.
- Save and load shopping lists automatically.
- Input validation and error handling.
- Confirmation dialogs and keyboard shortcuts.

## Technologies

- Python 3
- Tkinter
- JSON
- Git

## Project Structure

```text
shopping-list-manager/
├── main.py
├── shopping_list.py
├── storage.py
├── README.md
└── .gitignore
```

The application also creates `shopping_list.json` for shopping list data and `settings.json` for user preferences.

## Requirements

- Python 3
- Tkinter

No additional packages are required.

## How to Run

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/shopping-list-manager.git
```

Navigate to the project folder:

```bash
cd shopping-list-manager
```

Run the application:

```bash
python main.py
```

## Data Storage

Shopping lists and application settings are stored locally in JSON files. Data is saved automatically when the application closes.