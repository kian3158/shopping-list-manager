import tkinter as tk


def main():
    root = tk.Tk()

    root.title("Shopping List Manager")
    root.geometry("600x450")
    root.resizable(False, False)

    title_label = tk.Label(
        root,
        text="Shopping List Manager",
        font=("Arial", 20, "bold")
    )

    title_label.pack(pady=20)

    root.mainloop()


if __name__ == "__main__":
    main()