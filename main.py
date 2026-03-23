import tkinter as tk
from ui.main_window import PantoneApp

def main():

    root = tk.Tk()

    app = PantoneApp(root)

    root.mainloop()


if __name__ == "__main__":
    main()