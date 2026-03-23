import tkinter as tk


class PantoneSuggestions:

    def __init__(self, root, entry, db, select_callback):

        self.root = root
        self.entry = entry
        self.db = db
        self.select_callback = select_callback

        self.popup = None
        self.listbox = None

        self.entry.bind("<KeyRelease>", self.show)

    def show(self, event=None):

        query = self.entry.get()

        if len(query) < 2:
            self.hide()
            return

        suggestions = self.db.search_pantone(query)

        if not suggestions:
            self.hide()
            return

        if self.popup:
            self.popup.destroy()

        x = self.entry.winfo_rootx()
        y = self.entry.winfo_rooty() + self.entry.winfo_height()

        self.popup = tk.Toplevel(self.root)
        self.popup.overrideredirect(True)
        self.popup.geometry(f"200x150+{x}+{y}")

        self.listbox = tk.Listbox(self.popup, height=8)
        self.listbox.pack(fill="both", expand=True)

        for s in suggestions[:15]:
            self.listbox.insert(tk.END, s[0])

        self.listbox.bind("<<ListboxSelect>>", self.select)
        self.listbox.bind("<Return>", self.select)

    def select(self, event=None):

        if not self.listbox.curselection():
            return

        value = self.listbox.get(self.listbox.curselection())

        self.entry.delete(0, tk.END)
        self.entry.insert(0, value)

        self.hide()

        self.select_callback()

    def hide(self):

        if self.popup:
            self.popup.destroy()
            self.popup = None

#    self.listbox_popup.bind("<<ListboxSelect>>", self.select_suggestion)
#    self.listbox_popup.bind("<Return>", self.select_suggestion)