import tkinter as tk
from tkinter import *
from database.db_manager import DatabaseManager
from config.colors import COLOR_MAPPING
from ui.suggestions import PantoneSuggestions
from services.calculator import CalcFunctionsCustom
from config.colors import COLOR_MAPPING
from menu_app.menu_bar import MenuBar
from tkcolorpicker import askcolor
import pyperclip 
from tkinter import messagebox

class PantoneApp:

    def __init__(self,root):

        self.root=root
        for i in range(5):
            self.root.columnconfigure(i, weight=1)
        self.db=DatabaseManager()

        root.title("Pantone калькулятор")
        root.geometry("440x370+200+200")
        root.resizable(False, False)
        root.config(bg="#c8edd0")
        root.iconbitmap('./resources/pantone.ico')
        self.var = tk.IntVar()
        self.var.set(1)
        self.menu_bar = MenuBar(self.root, self)
        

        self.create_ui()

    def create_ui(self):

        self.entry_pantone=Entry(self.root, width=5, relief=tk.GROOVE, justify='center', font=('Arial', 11, 'bold'))
        self.entry_pantone.grid(row=0, column=1, columnspan=2, sticky='nsew')

        self.suggestions = PantoneSuggestions(
            self.root,
            self.entry_pantone,
            self.db,
            self.fill_ink_info
        )

        self.entry_mass=Entry(self.root, width=12, relief=tk.GROOVE, justify='center', font=('Arial', 11, 'bold'))
        self.entry_mass.grid(row=0, column=3, columnspan=2, stick='nse')
        self.entry_mass.bind("<Return>", lambda e: self.calculate())
        # создание полей Entry для отображения информации об чернилах
        
        #rounding_precision = 1
        self.rb1 = tk.Radiobutton(self.root, text='0.1', variable=self.var, value=1, width=3)
        self.rb1 .grid(row=8, column=2, sticky='ns', padx=(2, 2), pady=(2, 2))
        self.rb2 = tk.Radiobutton(self.root, text='0.02', variable=self.var, value=2, width=3)
        self.rb2 .grid(row=9, column=2, padx=(2, 2), pady=(2, 2))
        self.rb3 = tk.Radiobutton(self.root, text='0.003', variable=self.var, value=3, width=3)
        self.rb3.grid(row=10, column=2, padx=(2, 2), pady=(2, 2))
        self.mass1 = tk.Entry(self.root, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center') 
        self.mass1.grid(row=2, column=3, columnspan=2, sticky='ew')
        self.mass2 = tk.Entry(self.root, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center') 
        self.mass2.grid(row=3, column=3, columnspan=2, sticky='ew')
        self.mass3 = tk.Entry(self.root, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center')
        self.mass3.grid(row=4, column=3, columnspan=2, sticky='ew')
        self.mass4 = tk.Entry(self.root, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center')
        self.mass4.grid(row=5, column=3, columnspan=2, sticky='ew')
        
        
        self.label_name_color = tk.Label(self.root, text='Pantone ® :', font=('Arial', 10, 'bold'), padx=1, pady=5, bg='#B3B3B0', relief=tk.RAISED, bd=3)
        self.label_name_color.grid(row=0, column=0, sticky='ew')
       
        self.label_2 = tk.Label(self.root, text='Масса краски:', font=('Arial', 10, 'bold'), padx=1, pady=5, bg='#B3B3B0', relief=tk.RAISED, bd=3)
        self.label_2.grid(row=0, column=3, sticky='w')
     
        self.label_3 = tk.Label(self.root, text='Базовые цвета ', font=('Arial', 10, 'bold'), padx=5, pady=5, fg='blue', relief=tk.RAISED, bd=3)
        self.label_3.grid(row=1, column=0, columnspan=2, sticky='ew')
        self.label_4 = tk.Label(self.root, text='%', font=('Arial', 10, 'bold'), padx=5, pady=5, fg='blue', relief=tk.RAISED, bd=3)
        self.label_4.grid(row=1, column=2, columnspan=1, sticky='ew')
        self.label_5 = tk.Label(self.root, text='Масса основных цветов(..)', font=('Arial', 10, 'bold'), padx=5, pady=5, fg='blue', relief=tk.RAISED, bd=3)
        self.label_5.grid(row=1, column=3, columnspan=2, sticky='ew')
      

        self.ink1 = tk.Entry(self.root, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center') 
        self.ink1.grid(row=2, column=0, columnspan=2, sticky='ew')
        self.ink2 = tk.Entry(self.root, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center') 
        self.ink2.grid(row=3, column=0, columnspan=2, sticky='ew')
        self.ink3 = tk.Entry(self.root, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center')
        self.ink3.grid(row=4, column=0, columnspan=2, sticky='ew')
        self.ink4 = tk.Entry(self.root, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center')
        self.ink4.grid(row=5,column=0, columnspan=2, sticky='ew')
        self.percent1 = tk.Entry(self.root, width=4, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2) 
        self.percent1.grid(row=2, column=2, sticky='ew')
        self.percent2 = tk.Entry(self.root, width=4, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2) 
        self.percent2.grid(row=3, column=2, sticky='ew')
        self.percent3 = tk.Entry(self.root, width=4, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2) 
        self.percent3.grid(row=4, column=2, sticky='ew')
        self.percent4 = tk.Entry(self.root, width=4, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2)
        self.percent4.grid(row=5, column=2, sticky='ew')
      
        self.f_simple = tk.Frame(self.root, width=50, bg='#c8edd0')
        self.f_simple.grid(row=9, column=0, columnspan=2, rowspan=2, stick='nswe', padx=(2, 2), pady=(2, 2))
        
        self.simple_color_p = tk.Label(self.f_simple, text='PANTONE®', font=('Arial', 15, 'bold'))
        self.simple_color_p.pack(side="bottom", expand=True, fill='x')
        self.simple_color_p.bind("<Button-1>", self.select_color)

        self.color_preview = tk.Label(self.f_simple, width=20, height=5)
        self.color_preview.pack(side="top", expand=True, fill='x')

        self.clean = tk.Button(self.root, width=8, text='Clean', font=('Arial', 10, 'bold'), relief=tk.GROOVE, bd=5, command=self.clear_all_entries)
        self.clean.grid(row=8, column=1, padx=(5, 5), pady=(5, 5))

        self.calculator = CalcFunctionsCustom(
            self.entry_mass,
            self.percent1,
            self.percent2,
            self.percent3,
            self.percent4,
            self.mass1,
            self.mass2,
            self.mass3,
            self.mass4,
            self.var
        )
        self.calculate = tk.Button(self.root, width=8,text="Calculate", font=('Arial', 10, 'bold'), relief=tk.GROOVE, bd=5, command=self.calculator.calculate_ink_custom)
        self.calculate.grid(row=8, column=3, padx=(5, 5), pady=(5, 5))

        self.calculate_for_percent = tk.Button(self.root, width=8,text="Calc_%", font=('Arial', 10, 'bold'), relief=tk.GROOVE, bd=5, command=self.calculator.calculate_percent_custom)
        self.calculate_for_percent.grid(row=8, column=4, padx=(5, 5), pady=(5, 5))
    
    def clear_all_entries(self):
        self.percent1.delete(0, tk.END)
        self.percent2.delete(0, tk.END)
        self.percent3.delete(0, tk.END)
        self.percent4.delete(0, tk.END)
        self.entry_mass.delete(0, tk.END)
        self.entry_pantone.delete(0, tk.END)
        self.ink1.delete(0, tk.END)
        self.ink2.delete(0, tk.END)
        self.ink3.delete(0, tk.END)
        self.ink4.delete(0, tk.END)
        self.mass1.delete(0, tk.END)
        self.mass2.delete(0, tk.END)
        self.mass3.delete(0, tk.END)
        self.mass4.delete(0, tk.END)
        self.color_preview.configure(bg="white")


    def fill_ink_info(self):

        pantone = self.entry_pantone.get()
    
        row = self.db.get_pantone(pantone)
    
        if not row:
            return
    
        hex_code = row[1]
    
        inks = [row[2], row[4], row[6], row[8]]
        percents = [row[3], row[5], row[7], row[9]]
    
        ink_entries = [self.ink1, self.ink2, self.ink3, self.ink4]
        percent_entries = [self.percent1, self.percent2, self.percent3, self.percent4]
    
        for i in range(4):
    
            ink_entries[i].delete(0, tk.END)
            percent_entries[i].delete(0, tk.END)
    
            if inks[i]:
                ink_entries[i].insert(0, inks[i])
    
                # 🔹 установка цвета текста
                color = COLOR_MAPPING.get(inks[i], "black")
                ink_entries[i].config(fg=color)
    
            if percents[i]:
                percent_entries[i].insert(0, percents[i])
    
        if hex_code:
            self.color_preview.config(bg=hex_code)

    def select_color(self, event):
        # Получаем текущий цвет из фона метки simple_color
        current_color = self.color_preview.cget('bg')  # Получаем текущий цвет фона
    
        # Копируем текущий цвет в буфер обмена перед открытием color picker
        if current_color:  # Проверяем, есть ли цвет
            pyperclip.copy(current_color)  # Копируем цвет в буфер обмена
            #messagebox.showinfo("Информация", f"Цвет {current_color} скопирован в буфер обмена.")
    
        # Открываем диалоговое окно выбора цвета
        color = askcolor(color=current_color)  
    
        if color[1]:  # Если цвет был выбран
            self.color_preview.configure(bg=color[1])  # Устанавливаем выбранный цвет в качестве фона метки
            self.selected_hex_code = color[1]  # Сохраняем выбранный цвет как hex-код
        else:
            self.selected_hex_code = None  # Если цвет не был выбран, обнуляем значение
            messagebox.showerror("Ошибка", "Цвет не был выбран. Пожалуйста, выберите цвет.")

    def update_label_text(self, new_text):
        self.label_name_color.config(text=new_text)
        self.simple_color_p.config(text=new_text)

    def close_all_toplevels_except(self, keep_window):
        """Закрывает все окна Toplevel, кроме указанного."""
        for window in self.root.winfo_children():
            if isinstance(window, tk.Toplevel) and window != keep_window:
                window.destroy()

    def clear_entries(self):
        for widget in self.root.winfo_children():
            if isinstance(widget, tk.Entry):
                widget.delete(0, tk.END)

    #Универсальный показ цветов:            
    def show_all_colors(self):
        palette = self.menu_bar.selected_palette.get()
        colors = self.db.get_color_names(palette)
    
        if not colors:
            return
    
        if not self.listbox:
            self.listbox = tk.Listbox(self.win, width=80, relief=tk.FLAT, bg="#FCE85F")
            self.listbox.bind("<<ListboxSelect>>", self.select_suggestion)
    
        self.listbox.place(x=300, y=80)
        self.listbox.delete(0, tk.END)
    
        for color in colors:
            self.listbox.insert(tk.END, color[0])
        self.listbox.bind("<Button-1>", lambda e: e.widget.focus_set())