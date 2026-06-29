import tkinter as tk

from gui import InitialScreen


def main():
    root = tk.Tk()
    InitialScreen(root)
    root.mainloop()


if __name__ == "__main__":
    main()