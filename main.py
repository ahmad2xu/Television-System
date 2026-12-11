import tkinter as tk
from tkinter import messagebox
from television import Television
from view import TVView
from controller import Controller


def main() -> None:
    """Run the television application."""
    root = tk.Tk()

    try:
        controller = Controller(
            Television(),
            TVView(root)
        )

    except tk.TclError as error:
        messagebox.showerror(
            'Interface error',
            str(error)
        )

        root.destroy()
        return

    root.mainloop()


if __name__ == '__main__':
    main()
