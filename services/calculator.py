import tkinter as tk
from tkinter import messagebox
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

class CalcFunctionsCustom:
    def __init__(self, entry2, percent1, percent2, percent3, percent4, mass1, mass2, mass3, mass4, var):
        self.entry_mass = entry2
        self.percent1 = percent1
        self.percent2 = percent2
        self.percent3 = percent3
        self.percent4 = percent4

        self.mass1 = mass1
        self.mass2 = mass2
        self.mass3 = mass3
        self.mass4 = mass4

        self.var = var

        # Подписка на изменение значений mass
        for mass in [self.mass1, self.mass2, self.mass3, self.mass4]:
            mass.bind('<Button-3>', self.update_entry_values)  # Подписка на Enter
        # Подписка на Enter в поле entry_mass
        self.entry_mass.bind('<Return>', self.calculate_ink_custom)

    def calculate_ink_custom(self, event=None):
        try:
            ink_mass = Decimal(self.entry_mass.get())
        except InvalidOperation:
            messagebox.showerror("Ошибка", "Введите корректное значение общей массы краски.")
            return

        def get_percent_value(percent_entry):
            try:
                return Decimal(percent_entry.get()) / Decimal(100)
            except InvalidOperation:
                return Decimal(0)

        percent_values = [get_percent_value(self.percent1), get_percent_value(self.percent2), 
                          get_percent_value(self.percent3), get_percent_value(self.percent4) 
                         ]

        ink_masses = [ink_mass * percent for percent in percent_values]

        rounding_precision = Decimal(10) ** -self.var.get()

        for i, mass in enumerate([self.mass1, self.mass2, self.mass3, self.mass4]):
            mass.delete(0, tk.END)
            if ink_masses[i] != 0:
                rounded_mass = ink_masses[i].quantize(rounding_precision, rounding=ROUND_HALF_UP)
                mass.insert(0, str(rounded_mass))
              

    def update_entry_values(self, event):
        widget = event.widget  # mass, по которому кликнули
    
        def get_decimal_safe(value):
            try:
                return Decimal(value)
            except (InvalidOperation, TypeError):
                return None
    
        # 🔹 значение текущего mass
        new_mass = get_decimal_safe(widget.get())
        if new_mass is None:
            return "break"
    
        masses = [
            self.mass1, self.mass2, self.mass3, self.mass4
            
        ]
    
        percents = [
            self.percent1, self.percent2, self.percent3, self.percent4   
        ]
    
        # 🔹 индекс текущего поля
        try:
            index = masses.index(widget)
        except ValueError:
            return "break"
    
        percent = get_decimal_safe(percents[index].get())
        if not percent or percent == 0:
            return "break"
    
        # 🔹 пересчёт общей массы
        entry_mass_value = (new_mass * Decimal(100)) / percent
        rounding_precision = Decimal(10) ** -self.var.get()
        entry_mass_value = entry_mass_value.quantize(rounding_precision, rounding=ROUND_HALF_UP)
    
        # 🔹 ОБНОВЛЯЕМ ТОЛЬКО entry_mass
        self.entry_mass.delete(0, tk.END)
        self.entry_mass.insert(0, str(entry_mass_value))

        # 🔹 3. ПЕРЕСЧИТЫВАЕМ ВСЕ mass
        self.calculate_ink_custom()
    
        # ⛔ полностью блокируем стандартную вставку
        return "break"
    
    
    
    

    def calculate_percent_custom(self, event=None):
        # Функция для получения значения из поля массы
        def get_mass_value(mass_entry):
            try:
                return Decimal(mass_entry.get())
            except InvalidOperation:
                return Decimal(0)
    
        # Получаем значения всех полей веса и суммируем их для общей массы
        ink_masses = [get_mass_value(self.mass1), get_mass_value(self.mass2), get_mass_value(self.mass3),
                      get_mass_value(self.mass4)]
    
        # Суммируем значения для получения общей массы
        total_mass = sum(ink_masses)
    
        # Проверяем, чтобы общая масса была больше нуля
        if total_mass == 0:
            messagebox.showerror("Ошибка", "Общая масса не может быть равна нулю. Введите хотя бы одно значение веса.")
            return
    
        # Округляем общую массу в соответствии с требуемой точностью
        rounding_precision = Decimal(10) ** -self.var.get()
        rounded_total_mass = total_mass.quantize(rounding_precision, rounding=ROUND_HALF_UP)
    
        # Обновляем поле с общей массой (entry_mass)
        self.entry_mass.delete(0, tk.END)
        self.entry_mass.insert(0, str(rounded_total_mass))
    
        # Рассчитываем проценты на основе введённых значений масс и общей массы
        percent_values = [(mass / total_mass) * Decimal(100) if total_mass != 0 else Decimal(0) for mass in ink_masses]
    
        # Проверка, чтобы сумма процентов не превышала 100
        total_percent = sum(percent_values)
        if total_percent > 100:
            messagebox.showerror("Ошибка", "Сумма процентов не может превышать 100%. Проверьте введённые значения.")
            return
    
        # Обновляем поля с процентами
        for i, percent in enumerate([self.percent1, self.percent2, self.percent3, self.percent4]):
            percent.delete(0, tk.END)
            if ink_masses[i] != 0:
                rounded_percent = percent_values[i].quantize(rounding_precision, rounding=ROUND_HALF_UP)
                percent.insert(0, str(rounded_percent))
    
    