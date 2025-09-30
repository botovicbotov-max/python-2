# import tkinter as tk
# from tkinter import ttk, messagebox
# from PIL import Image, ImageTk
# import math

# class MetalCalculator(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Расчёт металла")
#         self.geometry("900x650")
#         self.configure(padx=10, pady=10)
#
#         self.selected_metal = None
#         self.selected_assortment = None
#
#         self.density_map = {
#             "Черный": 7.85,
#             "Нержавейка": 7.9,
#             "Алюминий": 2.7,
#             "Медь": 8.96,
#             "Латунь": 8.4,
#             "Бронза": 8.8,
#             "Титан": 4.5
#         }
#
#         self.create_widgets()
#
#     def create_widgets(self):
#         title_label = tk.Label(self, text="Расчёт металла", font=("Arial", 20, "bold"))
#         title_label.pack(anchor="n")
#
#         main_frame = tk.Frame(self)
#         main_frame.pack(fill="both", expand=True, pady=10)
#
#         table_frame = tk.Frame(main_frame)
#         table_frame.pack(side="left", fill="y", padx=(0,20))
#
#         metal_label = tk.Label(table_frame, text="Металл", font=("Arial", 14, "bold"))
#         metal_label.grid(row=0, column=0, padx=5, pady=5)
#         assortment_label = tk.Label(table_frame, text="Ассортимент", font=("Arial", 14, "bold"))
#         assortment_label.grid(row=0, column=2, padx=5, pady=5)
#
#         metals = ["Черный", "Нержавейка", "Алюминий", "Медь", "Латунь", "Бронза", "Титан"]
#         self.metal_buttons = []
#         for i, metal in enumerate(metals, start=1):
#             btn = tk.Button(table_frame, text=metal, fg="blue", width=15,
#                             command=lambda m=metal: self.select_metal(m))
#             btn.grid(row=i, column=0, padx=5, pady=3)
#             self.metal_buttons.append(btn)
#
#         try:
#             image = Image.open("PipeCircle.png")
#             image = image.resize((80, 80), Image.LANCZOS)
#             self.photo = ImageTk.PhotoImage(image)
#             img_label = tk.Label(table_frame, image=self.photo)
#             img_label.place(x=20, y=350)
#             table_frame.grid_rowconfigure(1, weight=2)
#             table_frame.grid_columnconfigure(1, weight=1)
#         except Exception as e:
#             print("Ошибка загрузки изображения:", e)
#
#         assortments = [
#             "Арматура", "Балка/двутавр", "Квадрат", "Круг/пруток", "Лента",
#             "Лист/плита", "Труба круглая", "Отвод", "Труба профильная",
#             "Уголок", "Фланец плоский", "Швеллер", "Шестигранник"
#         ]
#         self.assortment_buttons = []
#         for i, assort in enumerate(assortments, start=1):
#             btn = tk.Button(table_frame, text=assort, fg="blue", width=20,
#                             command=lambda a=assort: self.select_assortment(a))
#             btn.grid(row=i, column=2, padx=5, pady=3)
#             self.assortment_buttons.append(btn)
#
#         right_frame = tk.Frame(main_frame)
#         right_frame.pack(side="left", fill="both", expand=True)
#
#         calc_label = tk.Label(right_frame, text="Расчёт веса", font=("Arial", 16, "bold"))
#         calc_label.pack(anchor="nw", pady=(0,10))
#
#         form_frame = tk.Frame(right_frame)
#         form_frame.pack(anchor="nw")
#
#         tk.Label(form_frame, text="Марка стали:").grid(row=0, column=0, sticky="w", pady=5)
#         self.steel_grade_entry = tk.Entry(form_frame, width=30)
#         self.steel_grade_entry.grid(row=0, column=1, pady=5)
#
#         tk.Label(form_frame, text="Внешний диаметр трубы D (см):").grid(row=1, column=0, sticky="w", pady=5)
#         self.d_entry = tk.Entry(form_frame, width=30)
#         self.d_entry.grid(row=1, column=1, pady=5)
#
#         tk.Label(form_frame, text="Толщина стенки t (см):").grid(row=2, column=0, sticky="w", pady=5)
#         self.t_entry = tk.Entry(form_frame, width=30)
#         self.t_entry.grid(row=2, column=1, pady=5)
#
#         tk.Label(form_frame, text="Длина L (см):").grid(row=3, column=0, sticky="w", pady=5)
#         self.l_entry = tk.Entry(form_frame, width=30)
#         self.l_entry.grid(row=3, column=1, pady=5)
#
#         calc_button = tk.Button(form_frame, text="Рассчитать", bg="blue", fg="white",
#                                 font=("Arial", 12, "bold"), command=self.calculate_weight)
#         calc_button.grid(row=4, column=0, columnspan=2, pady=15, sticky="ew")
#
#         bottom_frame = tk.Frame(self)
#         bottom_frame.pack(fill="x", side="bottom", pady=10)
#
#         separator = ttk.Separator(bottom_frame, orient='horizontal')
#         separator.pack(fill='x')
#
#         self.result_label = tk.Label(bottom_frame, text="Вес: --- кг", font=("Arial", 14))
#         self.result_label.pack(anchor="w", pady=5)
#
#     def select_metal(self, metal):
#         self.selected_metal = metal
#         for btn in self.metal_buttons:
#             btn.configure(relief="raised")
#             if btn.cget("text") == metal:
#                 btn.configure(relief="sunken")
#
#     def select_assortment(self, assort):
#         self.selected_assortment = assort
#         for btn in self.assortment_buttons:
#             btn.configure(relief="raised")
#             if btn.cget("text") == assort:
#                 btn.configure(relief="sunken")
#
#     def calculate_weight(self):
#         if not self.selected_metal:
#             messagebox.showwarning("Ошибка", "Выберите металл")
#             return
#         if not self.selected_assortment:
#             messagebox.showwarning("Ошибка", "Выберите ассортимент")
#             return
#
#         try:
#             D = float(self.d_entry.get())
#             t = float(self.t_entry.get())
#             L = float(self.l_entry.get())
#         except ValueError:
#             messagebox.showerror("Ошибка", "Введите числовые значения для D, t и L")
#             return
#
#         if D <= 0 or t <= 0 or L <= 0:
#             messagebox.showerror("Ошибка", "Значения D, t и L должны быть положительными")
#             return
#         if t >= D/2:
#             messagebox.showerror("Ошибка", "Толщина стенки должна быть меньше половины диаметра")
#             return
#
#         density = self.density_map.get(self.selected_metal, 7.85)
#
#         r_outer = D / 2
#         r_inner = r_outer - t
#         volume = math.pi * L * (r_outer**2 - r_inner**2)
#
#         weight_grams = density * volume
#         weight_kg = weight_grams / 1000
#
#         self.result_label.config(text=f"Вес: {weight_kg:.2f} кг")
#
#
# if __name__ == "__main__":
#     app = MetalCalculator()
#     app.resizable(False, False)
#     app.mainloop()





# import tkinter as tk
# from tkinter import messagebox
#
# root = tk.Tk()
# root.title("Калькулятор")
# root.geometry("400x350")
#
# tk.Label(root, text="Калькулятор", font=("Arial", 16)).grid(row=0, column=0, columnspan=2, pady=10)
#
# tk.Label(root, text="Введите 1 число").grid(row=1, column=0, padx=5, pady=5, sticky='w')
# entry1 = tk.Entry(root, width=15)
# entry1.grid(row=1, column=1, padx=5, pady=5)
#
# tk.Label(root, text="Введите 2 число").grid(row=2, column=0, padx=5, pady=5, sticky='w')
# entry2 = tk.Entry(root, width=15)
# entry2.grid(row=2, column=1, padx=5, pady=5)
#
# formula_label = tk.Label(root, text="", font=("Arial", 14))
# formula_label.grid(row=3, column=0, columnspan=2, pady=10)
#
# tk.Label(root, text="Результат:", font=("Arial", 14)).grid(row=5, column=0, pady=5, sticky='w')
# result_var = tk.StringVar()
# tk.Label(root, textvariable=result_var, font=("Arial", 24, "bold"), fg="red").grid(row=6, column=0, pady=5, sticky='w')
#
# button_frame = tk.Frame(root)
# button_frame.grid(row=1, column=2, rowspan=5, padx=10)
#
# def calculate(op):
#     try:
#         a = float(entry1.get())
#         b = float(entry2.get())
#         if op == '+':
#             res = a + b
#         elif op == '-':
#             res = a - b
#         elif op == '*':
#             res = a * b
#         elif op == '/':
#             if b == 0:
#                 messagebox.showerror("Ошибка", "Деление на ноль невозможно")
#                 return
#             res = a / b
#         formula_label.config(text=f"{a} {op} {b}")
#         result_var.set(str(res))
#     except ValueError:
#         messagebox.showerror("Ошибка", "Введите корректные числа")
#
# def clear():
#     entry1.delete(0, tk.END)
#     entry2.delete(0, tk.END)
#     result_var.set("")
#     formula_label.config(text="")
#
# tk.Button(button_frame, text="+", width=8, command=lambda: calculate('+')).pack(pady=2)
# tk.Button(button_frame, text="-", width=8, command=lambda: calculate('-')).pack(pady=2)
# tk.Button(button_frame, text="*", width=8, command=lambda: calculate('*')).pack(pady=2)
# tk.Button(button_frame, text="/", width=8, command=lambda: calculate('/')).pack(pady=2)
# tk.Button(button_frame, text="Очистить", width=8, command=clear).pack(pady=10)
#
# root.mainloop()



# import tkinter as tk
# from tkinter import messagebox
#
# def place_order():
#     toppings = []
#     for i, var in enumerate(topping_vars):
#         if var.get() == 1:
#             toppings.append(topping_names[i])
#
#     if not toppings:
#         messagebox.showerror('No toppings', 'Please select at least one topping.')
#         return
#
#     add_ons = []
#     for i, var in enumerate(add_on_vars):
#         if var.get() == 1:
#             add_ons.append(add_ons_names[i])
#
#     msg = f"Thank you for your order!\n\nToppings: {', '.join(toppings)}"
#     if add_ons:
#         msg += f"\nAdd-ons: {', '.join(add_ons)}"
#     messagebox.showinfo("Order Confirmation", msg)
#
# window = tk.Tk()
# window.title("Panucci's Pizza")
#
# topping_label = tk.Label(window, text="Select your toppings:")
# topping_label.grid(row=0, column=0, sticky='w')
#
# topping_names = ['Pepperoni', 'Mushroom', 'Onion', 'Sausage', 'Bacon']
# topping_vars = []
#
# for i, topping in enumerate(topping_names):
#     var = tk.IntVar()
#     topping_vars.append(var)
#     cb = tk.Checkbutton(window, text=topping, variable=var, padx=20)
#     cb.grid(row=i+1, column=0, sticky='w')
#
# add_ons_label = tk.Label(window, text="Add-ons:")
# add_ons_label.grid(row=len(topping_names)+1, column=0, sticky='w', pady=(10,0))
#
# add_ons_names = ["Extra Cheese", "Delivery"]
# add_on_vars = []
#
# for i, item in enumerate(add_ons_names):
#     var = tk.IntVar()
#     add_on_vars.append(var)
#     cb = tk.Checkbutton(window, text=item, variable=var)
#     cb.grid(row=len(topping_names)+2+i, column=0, sticky='w')
#
# order_button = tk.Button(window, text="Place Order", command=place_order)
# order_button.grid(row=len(topping_names)+len(add_ons_names)+2, column=0, pady=(10,0))
#
# window.mainloop()


# import tkinter as tk
#
# def place_order():
#     selected_fruits = [fruit for fruit, var in zip(fruit_names, fruit_vars) if var.get() == 1]
#     selected_add_ons = [item for item, var in zip(add_ons_names, add_on_vars) if var.get() == 1]
#     selected_drink = drink_var.get()
#
#     if not selected_fruits:
#         result_label.config(text="Ошибка: выберите хотя бы один фрукт.", fg="red")
#         return
#
#     if selected_drink == "":
#         result_label.config(text="Ошибка: выберите напиток.", fg="red")
#         return
#
#     result_text = f"Вы выбрали фрукты: {', '.join(selected_fruits)}\n"
#     result_text += f"Добавки: {', '.join(selected_add_ons) if selected_add_ons else 'нет'}\n"
#     result_text += f"Напиток: {selected_drink}"
#
#     result_label.config(text=result_text, fg="black")
#
# root = tk.Tk()
# root.title("Выбор фруктов")
# root.geometry("500x500")
#
# frame = tk.Frame(root)
# frame.grid(row=0, column=0, sticky='nsew')
#
# root.grid_rowconfigure(0, weight=1)
# root.grid_columnconfigure(0, weight=1)
#
# fruit_label = tk.Label(frame, text="Выберите фрукты:")
# fruit_label.grid(row=0, column=0, sticky='w')
#
# fruit_names = ['Яблоко', 'Банан', 'Апельсин', 'Виноград', 'Киви']
# fruit_vars = []
#
# for i, fruit in enumerate(fruit_names):
#     var = tk.IntVar()
#     fruit_vars.append(var)
#     cb = tk.Checkbutton(frame, text=fruit, variable=var, padx=20)
#     cb.grid(row=i+1, column=0, sticky='w')
#
# add_ons_label = tk.Label(frame, text="Выберите добавки:")
# add_ons_label.grid(row=len(fruit_names)+1, column=0, sticky='w', pady=(10,0))
#
# add_ons_names = ["Мёд", "Йогурт"]
# add_on_vars = []
#
# for i, item in enumerate(add_ons_names):
#     var = tk.IntVar()
#     add_on_vars.append(var)
#     cb = tk.Checkbutton(frame, text=item, variable=var)
#     cb.grid(row=len(fruit_names)+2+i, column=0, sticky='w')
#
# drink_label = tk.Label(frame, text="Выберите напиток:")
# drink_label.grid(row=len(fruit_names)+len(add_ons_names)+3, column=0, sticky='w', pady=(10,0))
#
# drink_var = tk.StringVar(value="")
# drinks = ["Вода", "Сок", "Чай"]
#
# for i, drink in enumerate(drinks):
#     rb = tk.Radiobutton(frame, text=drink, variable=drink_var, value=drink)
#     rb.grid(row=len(fruit_names)+len(add_ons_names)+4+i, column=0, sticky='w')
#
# order_button = tk.Button(frame, text="Выбрать", command=place_order)
# order_button.grid(row=len(fruit_names)+len(add_ons_names)+len(drinks)+5, column=0, pady=(10,0))
#
# result_label = tk.Label(frame, text="", justify='left')
# result_label.grid(row=len(fruit_names)+len(add_ons_names)+len(drinks)+6, column=0, sticky='w', pady=(10,0))
#
# for i in range(len(fruit_names)+len(add_ons_names)+len(drinks)+7):
#     frame.grid_rowconfigure(i, weight=0)
# frame.grid_columnconfigure(0, weight=1)
#
# for widget in frame.winfo_children():
#     widget.grid_configure(padx=20)
#
# root.mainloop()


# from tkinter import *
# from tkinter import ttk
#
# root = Tk()
# root.title("Тест с двумя вопросами")
# root.geometry("450x400")
# root.resizable(False, False)
#
# position = {"padx": 10, "pady": 5, "anchor": NW}
#
# # Вопрос 1: Сколько будет 2+2?
# question1_text = "1. Сколько будет 2 + 2?"
# q1_options = ["3", "4", "5", "6"]
# correct_answer1 = "4"
#
# # Вопрос 2: Выбор цвета
# question2_text = "2. Какой цвет алицетворяет траву выберите правильный?"
# colors = {
#     "Красный": "#FF0000",
#     "Зеленый": "#00FF00",
#     "Синий": "#0000FF",
#     "Желтый": "#FFFF00"
# }
# correct_answer2 = "Зеленый"
#
# # Переменные для ответов
# answer1_var = StringVar(value="")  # для первого вопроса
# answer2_var = StringVar(value="")  # для второго вопроса
#
# result = StringVar()
#
# def check_answers():
#     errors = []
#     # Проверка первого вопроса
#     if answer1_var.get() == "":
#         errors.append("Пожалуйста, выберите ответ в 1 вопросе.")
#     elif answer1_var.get() != correct_answer1:
#         errors.append(f"Ответ неверный в 1 вопросе. Правильный ответ: {correct_answer1}")
#
#     # Проверка второго вопроса
#     if answer2_var.get() == "":
#         errors.append("Пожалуйста, выберите ответ во 2 вопросе.")
#     elif answer2_var.get() != correct_answer2:
#         errors.append(f"Ответ неверный во 2 вопросе. Правильный ответ: {correct_answer2}")
#
#     if errors:
#         result.set("\n".join(errors))
#     else:
#         result.set("Поздравляем! Все ответы верны.")
#
# # --- Вопрос 1 ---
# label_q1 = ttk.Label(root, text=question1_text, font=("Arial", 12))
# label_q1.pack(**position)
#
# for option in q1_options:
#     rb = ttk.Radiobutton(root, text=option, value=option, variable=answer1_var)
#     rb.pack(**position)
#
# # --- Вопрос 2 ---
# label_q2 = ttk.Label(root, text=question2_text, font=("Arial", 12))
# label_q2.pack(**position)
#
# for color_name, hex_code in colors.items():
#     frame = Frame(root)
#     frame.pack(**position, fill=X)
#
#     rb = ttk.Radiobutton(frame, text=color_name, value=color_name, variable=answer2_var)
#     rb.pack(side=LEFT)
#
#     color_label = Label(frame, background=hex_code, width=3, relief="ridge")
#     color_label.pack(side=LEFT, padx=8)
#
# # Кнопка проверки
# btn_check = ttk.Button(root, text="Проверить", command=check_answers)
# btn_check.pack(**position)
#
# # Вывод результата
# result_label = ttk.Label(root, textvariable=result, font=("Arial", 12), foreground="red")
# result_label.pack(**position)
#
# root.mainloop()


# import tkinter as tk
# from tkinter import ttk
# from tkinter import messagebox
#
# # Попытка импорта pymysql с обработкой
# try:
#     import pymysql
#     from pymysql.err import Error
#     DB_AVAILABLE = True
#     print("Pymysql импортирован успешно!")
# except ImportError as e:
#     print(f"Ошибка импорта pymysql: {e}. Установите: conda install -c anaconda pymysql")
#     DB_AVAILABLE = False
#     pymysql = None  # Чтобы избежать NameError ниже
#     Error = Exception  # Заглушка для except
#
# class StudentApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Ввод данных студента")
#         self.root.geometry("800x400")
#
#         # Основной контейнер
#         self.main_container = ttk.Frame(root, padding="10")
#         self.main_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
#
#         root.columnconfigure(0, weight=1)
#         root.rowconfigure(0, weight=1)
#         self.main_container.columnconfigure(1, weight=1)
#
#         # Левый фрейм для ввода
#         self.left_frame = ttk.Frame(self.main_container, relief="solid", borderwidth=1, padding="10")
#         self.left_frame.grid(row=0, column=0, sticky=(tk.W, tk.N), padx=(0, 10))
#
#         ttk.Label(self.left_frame, text="Фамилия:").grid(row=0, column=0, sticky=tk.W, pady=5)
#         self.surname_entry = ttk.Entry(self.left_frame, width=20)
#         self.surname_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5)
#
#         ttk.Label(self.left_frame, text="Имя:").grid(row=1, column=0, sticky=tk.W, pady=5)
#         self.name_entry = ttk.Entry(self.left_frame, width=20)
#         self.name_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
#
#         ttk.Label(self.left_frame, text="Отчество:").grid(row=2, column=0, sticky=tk.W, pady=5)
#         self.patronymic_entry = ttk.Entry(self.left_frame, width=20)
#         self.patronymic_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)
#
#         ttk.Label(self.left_frame, text="Дата рождения (ДД.ММ.ГГГГ):").grid(row=3, column=0, sticky=tk.W, pady=5)
#         self.birthdate_entry = ttk.Entry(self.left_frame, width=20)
#         self.birthdate_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5)
#
#         ttk.Label(self.left_frame, text="Стипендия:").grid(row=4, column=0, sticky=tk.W, pady=5)
#         self.scholarship_entry = ttk.Entry(self.left_frame, width=20)
#         self.scholarship_entry.grid(row=4, column=1, sticky=(tk.W, tk.E), pady=5)
#
#         self.left_frame.columnconfigure(1, weight=1)
#
#         # Правый фрейм для отображения
#         self.right_frame = ttk.Frame(self.main_container, relief="solid", borderwidth=1, padding="10")
#         self.right_frame.grid(row=0, column=1, sticky=(tk.E, tk.N, tk.W))
#
#         ttk.Label(self.right_frame, text="Информация о студенте", font=("Arial", 14, "bold")).grid(row=0, column=0, pady=(0, 20))
#         self.info_labels = []
#
#         # Нижний фрейм для кнопки
#         self.bottom_frame = ttk.Frame(self.main_container)
#         self.bottom_frame.grid(row=1, column=0, columnspan=2, pady=20)
#         self.main_container.rowconfigure(0, weight=1)
#
#         # Кнопка с предупреждением, если БД недоступна
#         if not DB_AVAILABLE:
#             self.save_button = ttk.Button(self.bottom_frame, text="Сохранить (БД недоступна)", command=self.save_data_local)
#             self.save_button.grid(row=0, column=0)
#             messagebox.showwarning("Предупреждение", "База данных недоступна! Установите pymysql для сохранения в MySQL.\nСейчас данные сохранятся только локально в GUI.")
#         else:
#             self.save_button = ttk.Button(self.bottom_frame, text="Сохранить", command=self.save_data)
#             self.save_button.grid(row=0, column=0)
#
#     def _connect_to_db(self):
#         """Подключение к БД (только если pymysql доступен)"""
#         if not DB_AVAILABLE:
#             return None
#         try:
#             connection = pymysql.connect(
#                 host='localhost',  # Хост MySQL
#                 database='student_database',  # Имя БД (замените на своё)
#                 user='root',  # Пользователь
#                 password='',  # Пароль (пустой для XAMPP; замените на свой)
#                 charset='utf8mb4'  # Для русского
#             )
#             if connection.open:
#                 print("Подключение к БД успешно!")
#                 return connection
#         except Error as e:  # Теперь Error определён
#             print(f"Ошибка подключения: {e}")
#             messagebox.showerror("Ошибка подключения", f"Не удалось подключиться к БД: {e}")
#             return None
#
#     def save_data(self):
#         """Сохранение с БД"""
#         self._save_core(save_to_db=True)
#
#     def save_data_local(self):
#         """Сохранение только локально (без БД)"""
#         self._save_core(save_to_db=False)
#
#     def _save_core(self, save_to_db):
#         # Получаем данные
#         surname = self.surname_entry.get().strip()
#         name = self.name_entry.get().strip()
#         patronymic = self.patronymic_entry.get().strip()
#         birthdate = self.birthdate_entry.get().strip()
#         scholarship = self.scholarship_entry.get().strip()
#
#         if not all([surname, name, patronymic, birthdate, scholarship]):
#             messagebox.showwarning("Предупреждение", "Заполните все поля!")
#             return
#
#         # Сохранение в БД, если доступно
#         if save_to_db:
#             connection = self._connect_to_db()
#             if connection:
#                 try:
#                     cursor = connection.cursor()
#                     sql = "INSERT INTO students (surname, name, patronymic, birthdate, scholarship) VALUES (%s, %s, %s, %s, %s)"
#                     values = (surname, name, patronymic, birthdate, scholarship)
#                     cursor.execute(sql, values)
#                     connection.commit()
#                     print(f"Данные сохранены в БД: {surname} {name} {patronymic}")
#                     messagebox.showinfo("Успех", "Данные успешно сохранены в БД!")
#                 except Error as e:
#                     print(f"Ошибка сохранения: {e}")
#                     messagebox.showerror("Ошибка", f"Не удалось сохранить в БД: {e}")
#                 finally:
#                     if connection and connection.open:
#                         cursor.close()
#                         connection.close()
#             else:
#                 messagebox.showwarning("Предупреждение", "Сохранение в БД пропущено. Данные отображаются локально.")
#
#         # Отображение в GUI (всегда)
#         for label in self.info_labels:
#             label.destroy()
#         self.info_labels = []
#
#         row_start = 1
#         ttk.Label(self.right_frame, text=f"Фамилия: {surname}", font=("Arial", 11)).grid(row=row_start, column=0, sticky=tk.W, pady=5)
#         self.info_labels.append(self.right_frame.grid_slaves(row=row_start, column=0)[0])
#         row_start += 1
#
#         ttk.Label(self.right_frame, text=f"Имя: {name}", font=("Arial", 11)).grid(row=row_start, column=0, sticky=tk.W, pady=5)
#         self.info_labels.append(self.right_frame.grid_slaves(row=row_start, column=0)[0])
#         row_start += 1
#
#         ttk.Label(self.right_frame, text=f"Отчество: {patronymic}", font=("Arial", 11)).grid(row=row_start, column=0, sticky=tk.W, pady=5)
#         self.info_labels.append(self.right_frame.grid_slaves(row=row_start, column=0)[0])
#         row_start += 1
#
#         ttk.Label(self.right_frame, text=f"Дата рождения: {birthdate}", font=("Arial", 11)).grid(row=row_start, column=0, sticky=tk.W, pady=5)
#         self.info_labels.append(self.right_frame.grid_slaves(row=row_start, column=0)[0])
#         row_start += 1
#
#         ttk.Label(self.right_frame, text=f"Стипендия: {scholarship}", font=("Arial", 11)).grid(row=row_start, column=0, sticky=tk.W, pady=5)
#         self.info_labels.append(self.right_frame.grid_slaves(row=row_start, column=0)[0])
#
#         # Очистка полей
#         self.surname_entry.delete(0, tk.END)
#         self.name_entry.delete(0, tk.END)
#         self.patronymic_entry.delete(0, tk.END)
#         self.birthdate_entry.delete(0, tk.END)
#         self.scholarship_entry.delete(0, tk.END)
#
# if __name__ == "__main__":
#     root = tk.Tk()
#     app = StudentApp(root)
#     root.mainloop()

# import tkinter as tk
# from tkinter import ttk
# from tkinter import messagebox
# import sqlite3
#
# class StudentApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Ввод данных студента")
#         self.root.geometry("800x600")  # увеличил размер для отображения всех записей
#
#         self.db_path = "students.db"
#         self._init_db()
#
#         self.main_container = ttk.Frame(root, padding="10")
#         self.main_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
#         root.columnconfigure(0, weight=1)
#         root.rowconfigure(0, weight=1)
#         self.main_container.columnconfigure(1, weight=1)
#
#         # Левая часть для ввода
#         self.left_frame = ttk.Frame(self.main_container, relief="solid", borderwidth=1, padding="10")
#         self.left_frame.grid(row=0, column=0, sticky=(tk.W, tk.N), padx=(0, 10))
#         ttk.Label(self.left_frame, text="Фамилия:").grid(row=0, column=0, sticky=tk.W, pady=5)
#         self.surname_entry = ttk.Entry(self.left_frame, width=20)
#         self.surname_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5)
#
#         ttk.Label(self.left_frame, text="Имя:").grid(row=1, column=0, sticky=tk.W, pady=5)
#         self.name_entry = ttk.Entry(self.left_frame, width=20)
#         self.name_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
#
#         ttk.Label(self.left_frame, text="Отчество:").grid(row=2, column=0, sticky=tk.W, pady=5)
#         self.patronymic_entry = ttk.Entry(self.left_frame, width=20)
#         self.patronymic_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)
#
#         ttk.Label(self.left_frame, text="Дата рождения (ДД.ММ.ГГГГ):").grid(row=3, column=0, sticky=tk.W, pady=5)
#         self.birthdate_entry = ttk.Entry(self.left_frame, width=20)
#         self.birthdate_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5)
#
#         ttk.Label(self.left_frame, text="Стипендия:").grid(row=4, column=0, sticky=tk.W, pady=5)
#         self.scholarship_entry = ttk.Entry(self.left_frame, width=20)
#         self.scholarship_entry.grid(row=4, column=1, sticky=(tk.W, tk.E), pady=5)
#
#         self.left_frame.columnconfigure(1, weight=1)
#
#         # Правая часть для отображения
#         self.right_frame = ttk.Frame(self.main_container, relief="solid", borderwidth=1, padding="10")
#         self.right_frame.grid(row=0, column=1, sticky=(tk.E, tk.N, tk.W))
#         ttk.Label(self.right_frame, text="Информация о студенте", font=("Arial", 14, "bold")).grid(row=0, column=0, pady=(0, 20))
#         self.info_labels = []
#
#         # Нижняя панель для кнопки
#         self.bottom_frame = ttk.Frame(self.main_container)
#         self.bottom_frame.grid(row=1, column=0, columnspan=2, pady=20)
#         self.save_button = ttk.Button(self.bottom_frame, text="Сохранить", command=self.save_data)
#         self.save_button.grid(row=0, column=0)
#
#         # Загружаем все существующие записи при запуске
#         self.load_all_students()
#
#     def _init_db(self):
#         """Инициализация БД SQLite"""
#         try:
#             conn = sqlite3.connect(self.db_path)
#             cursor = conn.cursor()
#             cursor.execute('''
#                 CREATE TABLE IF NOT EXISTS students (
#                     id INTEGER PRIMARY KEY AUTOINCREMENT,
#                     surname TEXT NOT NULL,
#                     name TEXT NOT NULL,
#                     patronymic TEXT NOT NULL,
#                     birthdate TEXT NOT NULL,
#                     scholarship TEXT NOT NULL
#                 )
#             ''')
#             conn.commit()
#             conn.close()
#             print("Таблица students создана/проверена.")
#         except Exception as e:
#             print(f"Ошибка инициализации БД: {e}")
#             messagebox.showerror("Ошибка БД", f"Не удалось создать БД: {e}")
#
#     def _connect_to_db(self):
#         """Подключение к SQLite"""
#         try:
#             connection = sqlite3.connect(self.db_path)
#             return connection
#         except Exception as e:
#             print(f"Ошибка подключения: {e}")
#             messagebox.showerror("Ошибка подключения", f"Не удалось подключиться к БД: {e}")
#             return None
#
#     def load_all_students(self):
#         """Загружает все записи из базы и отображает их"""
#         # Очистить текущие метки
#         for label in self.info_labels:
#             label.destroy()
#         self.info_labels.clear()
#
#         conn = self._connect_to_db()
#         if conn:
#             try:
#                 cursor = conn.cursor()
#                 cursor.execute("SELECT * FROM students")
#                 rows = cursor.fetchall()
#                 start_row = 1
#                 for row in rows:
#                     self._display_student(row, start_row)
#                     start_row += 6  # чтобы не пересекались метки
#             except Exception as e:
#                 print(f"Ошибка при загрузке данных: {e}")
#             finally:
#                 conn.close()
#
#     def _display_student(self, row, start_row):
#         """Отображает данные студента в right_frame"""
#         # row: (id, surname, name, patronymic, birthdate, scholarship)
#         surname, name, patronymic, birthdate, scholarship = row[1], row[2], row[3], row[4], row[5]
#         self.info_labels.extend([
#             ttk.Label(self.right_frame, text=f"Фамилия: {surname}", font=("Arial", 11)).grid(row=start_row, column=0, sticky=tk.W, pady=5),
#             ttk.Label(self.right_frame, text=f"Имя: {name}", font=("Arial", 11)).grid(row=start_row+1, column=0, sticky=tk.W, pady=5),
#             ttk.Label(self.right_frame, text=f"Отчество: {patronymic}", font=("Arial", 11)).grid(row=start_row+2, column=0, sticky=tk.W, pady=5),
#             ttk.Label(self.right_frame, text=f"Дата рождения: {birthdate}", font=("Arial", 11)).grid(row=start_row+3, column=0, sticky=tk.W, pady=5),
#             ttk.Label(self.right_frame, text=f"Стипендия: {scholarship}", font=("Arial", 11)).grid(row=start_row+4, column=0, sticky=tk.W, pady=5),
#         ])
#
#     def save_data(self):
#         # Получение данных
#         surname = self.surname_entry.get().strip()
#         name = self.name_entry.get().strip()
#         patronymic = self.patronymic_entry.get().strip()
#         birthdate = self.birthdate_entry.get().strip()
#         scholarship = self.scholarship_entry.get().strip()
#
#         if not all([surname, name, patronymic, birthdate, scholarship]):
#             messagebox.showwarning("Предупреждение", "Заполните все поля!")
#             return
#
#         # Сохранение в БД
#         connection = self._connect_to_db()
#         if connection:
#             try:
#                 cursor = connection.cursor()
#                 sql = "INSERT INTO students (surname, name, patronymic, birthdate, scholarship) VALUES (?, ?, ?, ?, ?)"
#                 values = (surname, name, patronymic, birthdate, scholarship)
#                 cursor.execute(sql, values)
#                 connection.commit()
#                 print(f"Данные сохранены: {surname} {name} {patronymic}")
#                 messagebox.showinfo("Успех", "Данные успешно сохранены в БД!")
#             except Exception as e:
#                 print(f"Ошибка сохранения: {e}")
#                 messagebox.showerror("Ошибка", f"Не удалось сохранить в БД: {e}")
#             finally:
#                 connection.close()
#
#         # Обновляем отображение
#         self.load_all_students()
#
#         # Очистка полей
#         self.surname_entry.delete(0, tk.END)
#         self.name_entry.delete(0, tk.END)
#         self.patronymic_entry.delete(0, tk.END)
#         self.birthdate_entry.delete(0, tk.END)
#         self.scholarship_entry.delete(0, tk.END)
#
# if __name__ == "__main__":
#     root = tk.Tk()
#     app = StudentApp(root)
#     root.mainloop()


# шаблон позиционирование framov
# import tkinter as tk
# from tkinter import ttk
#
# # Create the main window
# root = tk.Tk()
# root.title("TTK Container Example")
# root.geometry("400x300")
#
# # Create a main container frame using ttk
# main_container = ttk.Frame(root, padding="10")
# main_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
#
# # Configure grid weights to make the container responsive
# root.columnconfigure(0, weight=1)
# root.rowconfigure(0, weight=1)
# main_container.columnconfigure(1, weight=1)  # Allow the right side to expand
#
# # Left frame (top-left corner) with some fields (e.g., labels and entries)
# left_frame = ttk.Frame(main_container, relief="solid", borderwidth=1, padding="5")
# left_frame.grid(row=0, column=0, sticky=(tk.W, tk.N), padx=(0, 5))  # Top-left, with padding to right
#
# # Add some example fields to the left frame
# ttk.Label(left_frame, text="Left Fields:").grid(row=0, column=0, sticky=tk.W, pady=2)
# ttk.Entry(left_frame, width=20).grid(row=1, column=0, sticky=(tk.W, tk.E), pady=2)
# ttk.Entry(left_frame, width=20).grid(row=2, column=0, sticky=(tk.W, tk.E), pady=2)
# left_frame.columnconfigure(0, weight=1)  # Make entries expandable
#
# # Right frame (top-right corner)
# right_frame = ttk.Frame(main_container, relief="solid", borderwidth=1, padding="5")
# right_frame.grid(row=0, column=1, sticky=(tk.E, tk.N))  # Top-right
#
# # Add some example content to the right frame
# ttk.Label(right_frame, text="Right Content:").grid(row=0, column=0, sticky=tk.W, pady=2)
# ttk.Button(right_frame, text="Button 1").grid(row=1, column=0, pady=2)
# ttk.Button(right_frame, text="Button 2").grid(row=2, column=0, pady=2)
#
# # Run the application
# root.mainloop()

# from tkinter import *
# from tkinter import ttk
#
#
# # удаление выделенного элемента
# def delete():
#     selection = languages_listbox.curselection()
#     # мы можем получить удаляемый элемент по индексу
#     # selected_language = languages_listbox.get(selection[0])
#     languages_listbox.delete(selection[0])
#
#
# # добавление нового элемента
# def add():
#     new_language = language_entry.get()
#     languages_listbox.insert(0, new_language)
#
#
# root = Tk()
# root.title("METANIT.COM")
# root.geometry("300x250")
# root.columnconfigure(index=0, weight=4)
# root.columnconfigure(index=1, weight=1)
# root.rowconfigure(index=0, weight=1)
# root.rowconfigure(index=1, weight=3)
# root.rowconfigure(index=2, weight=1)
#
# # текстовое поле и кнопка для добавления в список
# language_entry = ttk.Entry()
# language_entry.grid(column=0, row=0, padx=6, pady=6, sticky=EW)
# ttk.Button(text="Добавить", command=add).grid(column=1, row=0, padx=6, pady=6)
#
# # создаем список
# languages_listbox = Listbox()
# languages_listbox.grid(row=1, column=0, columnspan=2, sticky=EW, padx=5, pady=5)
#
# # добавляем в список начальные элементы
# languages_listbox.insert(END, "Python")
# languages_listbox.insert(END, "C#")
#
# ttk.Button(text="Удалить", command=delete).grid(row=2, column=1, padx=5, pady=5)
#
# root.mainloop()

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ввод данных студента")
        self.root.geometry("900x600")  # Увеличили размер окна для новых полей

        # Создаем основной контейнер с использованием ttk
        self.main_container = ttk.Frame(root, padding="10")
        self.main_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Настраиваем растяжение для основного окна
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        self.main_container.columnconfigure(1, weight=1)  # Правый фрейм может расширяться
        self.main_container.rowconfigure(0, weight=1)  # Верхний ряд растягивается

        # Левый фрейм для полей ввода
        self.left_frame = ttk.Frame(self.main_container, relief="solid", borderwidth=1, padding="10")
        self.left_frame.grid(row=0, column=0, sticky=(tk.W, tk.N), padx=(0, 10))

        # Поля ввода в левом фрейме
        labels = [
            "Фамилия:", "Имя:", "Отчество:", "Дата рождения (ДД.ММ.ГГГГ):",
            "Стипендия:", "Группа:", "Факультет:", "Email:", "Телефон:"
        ]
        self.entries = {}

        for i, label_text in enumerate(labels):
            ttk.Label(self.left_frame, text=label_text).grid(row=i, column=0, sticky=tk.W, pady=5)
            entry = ttk.Entry(self.left_frame, width=25)
            entry.grid(row=i, column=1, sticky=(tk.W, tk.E), pady=5)
            self.entries[label_text] = entry

        self.left_frame.columnconfigure(1, weight=1)

        # Правый фрейм для отображения данных студента
        self.right_frame = ttk.Frame(self.main_container, relief="solid", borderwidth=1, padding="10")
        self.right_frame.grid(row=0, column=1, sticky=(tk.E, tk.N, tk.W))

        ttk.Label(self.right_frame, text="Информация о студенте", font=("Arial", 14, "bold")).grid(row=0, column=0, pady=(0, 20))
        self.info_labels = []

        # Нижний фрейм для кнопки "Сохранить"
        self.bottom_frame = ttk.Frame(self.main_container)
        self.bottom_frame.grid(row=1, column=0, columnspan=2, pady=10)
        self.save_button = ttk.Button(self.bottom_frame, text="Сохранить", command=self.save_data)
        self.save_button.grid(row=0, column=0, padx=5)

        # Нижний фрейм для вывода данных и кнопки "Очистить"
        self.lower_frame = ttk.Frame(self.main_container, relief="solid", borderwidth=1, padding="10")
        self.lower_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        self.lower_frame.columnconfigure(0, weight=1)

        ttk.Label(self.lower_frame, text="Данные студента", font=("Arial", 12, "bold")).grid(row=0, column=0, sticky=tk.W, pady=(0, 10))

        # Текстовое поле с вертикальным скроллбаром
        self.lower_text = tk.Text(self.lower_frame, height=5, width=70, state='disabled', wrap='word')
        self.lower_text.grid(row=1, column=0, sticky=(tk.W, tk.E))

        self.scrollbar = ttk.Scrollbar(self.lower_frame, orient='vertical', command=self.lower_text.yview)
        self.scrollbar.grid(row=1, column=1, sticky=(tk.N, tk.S))
        self.lower_text['yscrollcommand'] = self.scrollbar.set

        self.clear_button = ttk.Button(self.lower_frame, text="Очистить", command=self.clear_lower_frame)
        self.clear_button.grid(row=2, column=0, pady=10, sticky=tk.E)

    def save_data(self):
        # Получаем данные из всех полей
        data = {}
        for label, entry in self.entries.items():
            value = entry.get().strip()
            if not value:
                messagebox.showwarning("Предупреждение", "Заполните все поля!")
                return
            data[label] = value

        # Очищаем предыдущие данные в правом фрейме
        for label in self.info_labels:
            label.destroy()
        self.info_labels = []

        # Добавляем новые данные в правый фрейм
        row_start = 1
        for label_text, value in data.items():
            # Убираем двоеточие из ключа для отображения
            display_label = label_text.rstrip(':')
            lbl = ttk.Label(self.right_frame, text=f"{display_label} {value}", font=("Arial", 11))
            lbl.grid(row=row_start, column=0, sticky=tk.W, pady=5)
            self.info_labels.append(lbl)
            row_start += 1

        # Выводим данные в нижний текстовый виджет
        self.lower_text.config(state='normal')
        self.lower_text.delete('1.0', tk.END)
        info_text = "\n".join(f"{label.rstrip(':')}: {value}" for label, value in data.items())
        self.lower_text.insert(tk.END, info_text)
        self.lower_text.config(state='disabled')

    def clear_lower_frame(self):
        self.lower_text.config(state='normal')
        self.lower_text.delete('1.0', tk.END)
        self.lower_text.config(state='disabled')


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()
