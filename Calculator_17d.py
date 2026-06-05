import tkinter as tk
from tkinter import ttk
import math
import random

class ModernCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Професионален Калкулатор & Образователен Тренажор 1-12 клас")
        self.root.geometry("950x550")

        self.col_bg = "#121212"
        self.col_panel = "#1E1E1E"
        self.col_display = "#000000"
        self.col_text = "#FFFFFF"
        self.col_text_dim = "#A0A0A0"

        self.col_btn_num = "#2C2C2C"
        self.col_btn_spec = "#404040"
        self.col_btn_op = "#05c46b"
        self.col_btn_eq = "#00d2d3"
        self.col_btn_clr = "#ff5e57"
        self.col_btn_school = "#e1b12c"
        self.col_btn_active = "#505050"

        self.root.configure(bg=self.col_bg)
        self.root.resizable(False, False)

        self.expression = ""
        self.current_problem_answer = None

        self.stat_correct = 0
        self.stat_wrong = 0
        self.stat_streak = 0

        self.font_main = ("Segoe UI", 12)
        self.font_btn = ("Segoe UI", 13, "bold")
        self.font_display = ("Consolas", 24, "bold")
        self.font_history = ("Consolas", 12)
        self.font_problem = ("Segoe UI", 26, "bold")
        self.font_stats = ("Segoe UI", 11)

        self.root.bind("<KeyPress>", self.handle_keyboard)
        self.create_ui()

        self.school_structure = {
            "1. Клас": {
                "Аритметика (Числата до 20)": ["Събиране и изваждане до 20", "Текстови задачи (до 20)"],
                "Геометрия (Фигури)": ["Преброяване на фигури и елементи"]
            },
            "2. Клас": {
                "Аритметика (Числата до 100)": ["Таблично умножение и деление", "Ред на действията (+, -, *, /)",
                                                "Текстови задачи"],
                "Геометрия (Мерни единици)": ["Обиколка на триъгълник и правоъгълник (см, дм)"]
            },
            "3. Клас": {
                "Алгебра (До 1000)": ["Извънтаблично умножение и деление", "Намиране на неизвестно число (X)"],
                "Геометрия (Лице и периметър)": ["Периметър на квадрат и правоъгълник"]
            },
            "4. Клас": {
                "Алгебра (Многоцифрени числа)": ["Умножение и деление с двуцифрено число", "Числови изрази със скоби"],
                "Геометрия (Лице)": ["Лице на правоъгълник и квадрат"]
            },
            "5. Клас": {
                "Дроби": ["Обикновени дроби (събиране/изваждане)", "Десетични дроби"],
                "Геометрия (Обем и Лице)": ["Лице на триъгълник и успоредник", "Обем на куб и паралелепипед"]
            },
            "6. Клас": {
                "Рационални числа и Пропорции": ["Действия с положителни и отрицателни числа", "Пропорции и проценти"],
                "Геометрия (Кръг и Окръжност)": ["Дължина на окръжност и лице на кръг"]
            },
            "7. Клас": {
                "Алгебра (Уравнения)": ["Цели изрази и формули за съкратено умножение", "Линейни уравнения"],
                "Геометрия (Триъгълници)": ["Ъгли в триъгълник (сума 180°)", "Еднакви триъгълници"]
            },
            "8. Клас": {
                "Алгебра (Квадратни корени)": ["Квадратни корени и ирационални числа",
                                               "Квадратни уравнения (Дискриминанта)"],
                "Геометрия (Питагорова теорема)": ["Питагорова теорема", "Средна отсечка и Вектори"]
            },
            "9. Клас": {
                "Алгебра (Функции и неравенства)": ["Линейни и квадратни неравенства", "Системи линейни уравнения"],
                "Геометрия (Подобие)": ["Подобни триъгълници", "Метрични зависимости в правоъгълен триъгълник"]
            },
            "10. Клас": {
                "Алгебра (Степени и Прогресии)": ["Коренуване и Ирационални уравнения",
                                                  "Аритметична и Геометрична прогресия"],
                "Геометрия (Тригонометрия)": ["Тригонометрични функции (sin, cos, tg, cotg)",
                                              "Тригонометрични зависимости"]
            },
            "11. Клас": {
                "Математически анализ и Статистика": ["Показателни и логаритмични уравнения",
                                                      "Комбинаторика (Пермутации, Вариации)"],
                "Геометрия (Стереометрия)": ["Прави призми, пирамиди, цилиндри, конуси"]
            },
            "12. Клас": {
                "Държавен Зрелостен Изпит (Матура)": ["Производни на функции", "Вероятности и Статистика"],
                "Геометрия (Планиметрия за матура)": ["Решаване на произволен триъгълник (Синусова/Косинусова теорема)"]
            }
        }

    def create_ui(self):
        main_frame = tk.Frame(self.root, bg=self.col_bg)
        main_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

        main_frame.columnconfigure(0, weight=1, minsize=440)
        main_frame.columnconfigure(1, weight=1, minsize=440)
        main_frame.rowconfigure(0, weight=1)

        calc_panel = tk.Frame(main_frame, bg=self.col_panel, bd=0, highlightthickness=1, highlightbackground="#333333")
        calc_panel.grid(row=0, column=0, padx=(0, 10), sticky="nsew")

        display_frame = tk.Frame(calc_panel, bg=self.col_display, bd=0)
        display_frame.pack(fill=tk.X, padx=15, pady=15)

        self.history_var = tk.StringVar(value="")
        lbl_history = tk.Entry(display_frame, textvariable=self.history_var, font=self.font_history,
                               bg=self.col_display, fg=self.col_text_dim, bd=0, justify="right", state="readonly")
        lbl_history.pack(fill=tk.X, padx=5, pady=(5, 0))

        self.display_var = tk.StringVar(value="0")
        self.entry_display = tk.Entry(display_frame, textvariable=self.display_var, font=self.font_display,
                                      bg=self.col_display, fg=self.col_text, bd=0, justify="right",
                                      insertbackground="white")
        self.entry_display.pack(fill=tk.X, padx=5, pady=(0, 5))

        buttons_frame = tk.Frame(calc_panel, bg=self.col_panel)
        buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        for i in range(6): buttons_frame.rowconfigure(i, weight=1)
        for i in range(4): buttons_frame.columnconfigure(i, weight=1)

        btns_data = [
            ('C', 0, 0, self.col_btn_clr), ('⌫', 0, 1, self.col_btn_clr), ('(', 0, 2, self.col_btn_spec),
            (')', 0, 3, self.col_btn_spec),
            ('√', 1, 0, self.col_btn_spec), ('x²', 1, 1, self.col_btn_spec), ('PI', 1, 2, self.col_btn_spec),
            ('/', 1, 3, self.col_btn_op),
            ('7', 2, 0, self.col_btn_num), ('8', 2, 1, self.col_btn_num), ('9', 2, 2, self.col_btn_num),
            ('*', 2, 3, self.col_btn_op),
            ('4', 3, 0, self.col_btn_num), ('5', 3, 1, self.col_btn_num), ('6', 3, 2, self.col_btn_num),
            ('-', 3, 3, self.col_btn_op),
            ('1', 4, 0, self.col_btn_num), ('2', 4, 1, self.col_btn_num), ('3', 4, 2, self.col_btn_num),
            ('+', 4, 3, self.col_btn_op),
            ('0', 5, 0, self.col_btn_num), ('.', 5, 1, self.col_btn_num), ('=', 5, 2, 2, self.col_btn_eq)
        ]

        for b_text, row, col, *extra in btns_data:
            c_span = extra[0] if extra and isinstance(extra[0], int) else 1
            b_color = extra[1] if len(extra) > 1 else (extra[0] if extra else self.col_btn_num)
            btn = tk.Button(buttons_frame, text=b_text, font=self.font_btn, bg=b_color, fg=self.col_text, bd=0,
                            command=lambda t=b_text: self.on_calc_btn_click(t))
            btn.grid(row=row, column=col, columnspan=c_span, padx=3, pady=3, sticky="nsew")

        quiz_panel = tk.Frame(main_frame, bg=self.col_panel, bd=0, highlightthickness=1, highlightbackground="#333333")
        quiz_panel.grid(row=0, column=1, padx=(10, 0), sticky="nsew")

        title_stats_frame = tk.Frame(quiz_panel, bg=self.col_panel)
        title_stats_frame.pack(fill=tk.X, padx=15, pady=15)

        tk.Label(title_stats_frame, text="Бърз Тренажор", font=("Segoe UI", 16, "bold"), bg=self.col_panel,
                 fg=self.col_btn_op).pack(anchor="w")
        self.lbl_stats = tk.Label(title_stats_frame, text="Правилни: 0 | Грешни: 0 | Серия: 0", font=self.font_stats,
                                  bg=self.col_panel, fg=self.col_text_dim)
        self.lbl_stats.pack(anchor="w", pady=(0, 10))

        btn_open_school = tk.Button(quiz_panel, text="🏫 УЧИЛИЩЕН ТРЕНАЖОР (1-12 КЛАС) 🏫", font=("Segoe UI", 12, "bold"),
                                    bg=self.col_btn_school, fg="#000000", bd=0, cursor="hand2",
                                    command=self.open_school_window)
        btn_open_school.pack(fill=tk.X, padx=15, pady=5, ipady=8)

        self.lbl_problem = tk.Label(quiz_panel, text="Генерирай задача отдолу 👇", font=("Segoe UI", 20, "bold"),
                                    bg=self.col_panel, fg=self.col_text)
        self.lbl_problem.pack(pady=(25, 15), fill=tk.X)

        quiz_action_frame = tk.Frame(quiz_panel, bg=self.col_panel)
        quiz_action_frame.pack(pady=5)

        self.entry_quiz = tk.Entry(quiz_action_frame, font=("Consolas", 18), justify="center", bd=1,
                                   bg=self.col_display, fg=self.col_text, insertbackground="white", width=8)
        self.entry_quiz.pack(side=tk.LEFT, padx=10, ipady=5)

        btn_check = tk.Button(quiz_action_frame, text="Провери ✅", font=self.font_btn, bg=self.col_btn_eq,
                              fg=self.col_text, bd=0, command=self.check_quiz_answer)
        btn_check.pack(side=tk.LEFT, padx=10, ipady=2)

        btn_generate = tk.Button(quiz_panel, text="Генерирайте случайна задача 🔄", font=self.font_btn,
                                 bg=self.col_btn_spec, fg=self.col_text, bd=0, command=self.generate_quick_problem)
        btn_generate.pack(pady=10, ipady=4)

        self.lbl_feedback = tk.Label(quiz_panel, text="", font=("Segoe UI", 13, "bold"), bg=self.col_panel)
        self.lbl_feedback.pack(fill=tk.X, pady=5)

    def open_school_window(self):
        school_win = tk.Toplevel(self.root)
        school_win.title("Училищна програма по математика (МОН 1-12 клас)")
        school_win.geometry("750x650")
        school_win.configure(bg=self.col_bg)
        school_win.grab_set()
        school_win.resizable(False, False)

        school_win.school_answer = None
        school_win.score_correct = 0

        tk.Label(school_win, text="🏫 Национален Математически Тренажор (1-12 клас)", font=("Segoe UI", 16, "bold"),
                 bg=self.col_bg, fg=self.col_btn_school).pack(pady=15)

        ctrl_frame = tk.Frame(school_win, bg=self.col_panel, bd=1, highlightthickness=1, highlightbackground="#333333")
        ctrl_frame.pack(fill=tk.X, padx=20, pady=5, ipady=5)

        tk.Label(ctrl_frame, text="Клас:", font=self.font_main, bg=self.col_panel, fg=self.col_text).grid(row=0,
                                                                                                          column=0,
                                                                                                          padx=10,
                                                                                                          pady=5,
                                                                                                          sticky="w")
        combo_class = ttk.Combobox(ctrl_frame, values=list(self.school_structure.keys()), font=self.font_main,
                                   state="readonly", width=12)
        combo_class.grid(row=0, column=1, padx=10, pady=5)
        combo_class.set("1. Клас")

        # 2. Избор на Раздел
        tk.Label(ctrl_frame, text="Раздел:", font=self.font_main, bg=self.col_panel, fg=self.col_text).grid(row=1,
                                                                                                            column=0,
                                                                                                            padx=10,
                                                                                                            pady=5,
                                                                                                            sticky="w")
        combo_section = ttk.Combobox(ctrl_frame, font=self.font_main, state="readonly", width=45)
        combo_section.grid(row=1, column=1, padx=10, pady=5)

        # 3. Избор на Тема
        tk.Label(ctrl_frame, text="Тема:", font=self.font_main, bg=self.col_panel, fg=self.col_text).grid(row=2,
                                                                                                          column=0,
                                                                                                          padx=10,
                                                                                                          pady=5,
                                                                                                          sticky="w")
        combo_topic = ttk.Combobox(ctrl_frame, font=("Segoe UI", 10), state="readonly", width=45)
        combo_topic.grid(row=2, column=1, padx=10, pady=5)

        def on_class_change(event=None):
            selected_class = combo_class.get()
            sections = list(self.school_structure[selected_class].keys())
            combo_section['values'] = sections
            combo_section.set(sections[0])
            on_section_change()

        def on_section_change(event=None):
            selected_class = combo_class.get()
            selected_section = combo_section.get()
            topics = self.school_structure[selected_class][selected_section]
            combo_topic['values'] = topics
            combo_topic.set(topics[0])

        combo_class.bind("<<ComboboxSelected>>", on_class_change)
        combo_section.bind("<<ComboboxSelected>>", on_section_change)

        on_class_change()

        lbl_school_prob = tk.Label(school_win, text="", font=("Segoe UI", 15, "bold"), bg=self.col_bg, fg=self.col_text,
                                   wraplength=700, justify="center")
        lbl_school_prob.pack(pady=35, fill=tk.BOTH, expand=True)

        action_frame = tk.Frame(school_win, bg=self.col_bg)
        action_frame.pack(pady=10)

        entry_school_ans = tk.Entry(action_frame, font=("Consolas", 20), justify="center", bg=self.col_display,
                                    fg=self.col_text, insertbackground="white", width=12)
        entry_school_ans.pack(side=tk.LEFT, padx=10, ipady=4)

        lbl_school_feed = tk.Label(school_win, text="", font=("Segoe UI", 13, "bold"), bg=self.col_bg)
        lbl_school_stats = tk.Label(school_win, text="Решени задачи в тази сесия: 0", font=self.font_stats,
                                    bg=self.col_bg, fg=self.col_text_dim)

        def generate_school_problem():
            cls = combo_class.get()
            topic = combo_topic.get()
            text_prob = ""
            ans = 0

            names = ["Иван", "Мария", "Петър", "Елена", "Георги", "Стефан"]

            if cls == "1. Клас":
                if "до 20" in topic:
                    n1, n2 = random.randint(6, 9), random.randint(5, 9)
                    text_prob, ans = f"{n1} + {n2} = ?", n1 + n2
                else:  # Геометрия
                    n = random.randint(3, 6)
                    text_prob, ans = f"Един триъгълник има 3 върха. Колко върха имат {n} триъгълника общо?", n * 3

            elif cls == "2. Клас":
                if "Умножение" in topic or "Ред" in topic:
                    n1, n2, n3 = random.randint(2, 5), random.randint(3, 6), random.randint(10, 30)
                    text_prob, ans = f"{n3} + {n1} * {n2} = ?", n3 + (n1 * n2)
                else:  # Геометрия
                    a, b, c = random.randint(5, 10), random.randint(5, 10), random.randint(5, 12)
                    text_prob, ans = f"Намерете обиколката (P) на триъгълник със страни a={a} см, b={b} см и c={c} см.", a + b + c

            elif cls == "3. Клас":
                if "неизвестно" in topic or "двуцифрено" in topic:
                    n1 = random.randint(12, 30)
                    text_prob, ans = f"X / 3 = {n1}. Намерете X.", n1 * 3
                else:  # Геометрия
                    a = random.randint(10, 25)
                    text_prob, ans = f"Намерете обиколката (P) на квадрат със страна a = {a} дм.", a * 4

            elif cls == "4. Клас":
                if "скоби" in topic or "двуцифрено" in topic:
                    text_prob, ans = "(120 - 20) * 4 = ?", 400
                else:  # Геометрия
                    a, b = random.randint(6, 12), random.randint(3, 5)
                    text_prob, ans = f"Намерете лицето (S) на правоъгълник със страни a = {a} см и b = {b} см.", a * b

            elif cls == "5. Клас":
                if "дроби" in topic:
                    text_prob, ans = "Пресметнете десетичния израз: 2.5 + 4.1 = ?", 6.6
                else:  # Геометрия
                    a, h = random.randint(10, 20), random.randint(4, 8)
                    text_prob, ans = f"Намерете лицето (S) на триъгълник със страна a = {a} см и височина h = {h} см.", int(
                        (a * h) / 2)

            elif cls == "6. Клас":
                if "Рационални" in topic:
                    n1, n2 = random.randint(-15, -5), random.randint(10, 25)
                    text_prob, ans = f"Пресметнете: {n1} + {n2} = ?", n1 + n2
                else:  # Геометрия
                    r = random.choice([7, 14, 21])
                    text_prob, ans = f"Намерете дължината на окръжност (C) с радиус r = {r} см при PI = 3.", 2 * 3 * r

            elif cls == "7. Клас":
                if "Уравнения" in topic:
                    n1 = random.randint(2, 5)
                    text_prob, ans = f"Решете уравнението: {n1}x - 5 = {n1 * 3 - 5}. Намерете x.", 3
                else:  # Геометрия
                    alpha, beta = random.randint(30, 60), random.randint(40, 80)
                    text_prob, ans = f"В триъгълник два от ъглите са alpha = {alpha}° и beta = {beta}°. Намерете третия ъгъл (gamma).", 180 - (
                                alpha + beta)

            elif cls == "8. Клас":
                if "корени" in topic:
                    text_prob, ans = "Решете уравнението x² = 64. Въведете положителния корен.", 8
                else:  # Геометрия Питагор
                    text_prob, ans = "В правоъгълен триъгълник катетите са a = 6 см и b = 8 см. Намерете хипотенузата c.", 10

            elif cls == "9. Клас":
                if "Системи" in topic:
                    text_prob, ans = "Ако x + y = 10 и x - y = 2, намерете стойността на x.", 6
                else:  # Геометрия Подобие
                    text_prob, ans = "Два триъгълника са подобни с коефициент k = 3. Ако обиколката на по-малкия е 15 см, колко е на по-големия?", 15 * 3

            elif cls == "10. Клас":
                if "Прогресии" in topic:
                    text_prob, ans = "В аритметична прогресия a1 = 2, а разликата d = 3. Намерете четвъртия член (a4).", 2 + 3 * 3
                else:  # Геометрия Тригонометрия
                    text_prob, ans = "Намерете стойноста на израза: 20 * sin(30°) = ?", 10

            elif cls == "11. Клас":
                if "логаритмични" in topic:
                    text_prob, ans = "Решете уравнението: log от x при основа 2 = 4. Намерете x.", 16
                else:  # Стереометрия
                    a = random.randint(3, 5)
                    text_prob, ans = f"Намерете обема (V) на куб с ръб a = {a} см.", a ** 3

            elif cls == "12. Клас":
                if "Матура" in topic:
                    text_prob, ans = "Ако вероятността дадено събитие да се падне е 0.25, колко пъти се очаква то да се случи при 200 опита?", 50
                else:  # Геометрия матура
                    text_prob, ans = "В триъгълник страни са a=5, b=8 и ъгъл гама между тях е 60 градуса. Намерете лицето (S), закръглено до цяло число. (Подсказка: S = 0.5*a*b*sin(60), ползвайте sin(60)=0.866)", 17

            school_win.school_answer = ans
            lbl_school_prob.config(text=text_prob)
            entry_school_ans.delete(0, tk.END)
            lbl_school_feed.config(text="")
            entry_school_ans.focus()

        def check_school_answer():
            if school_win.school_answer is None: return
            try:
                user_ans = float(entry_school_ans.get().strip())
                # Използваме math.isclose за десетични числа в 5. и 12. клас
                if math.isclose(user_ans, school_win.school_answer, abs_tol=0.1):
                    lbl_school_feed.config(text="Абсолютно вярно! Ти си гений! 🌟", fg="#2ecc71")
                    school_win.score_correct += 1
                else:
                    lbl_school_feed.config(text=f"Грешка. Верният отговор е: {school_win.school_answer}", fg="#ff4757")
                lbl_school_stats.config(text=f"Решени задачи в тази сесия: {school_win.score_correct}")
            except ValueError:
                lbl_school_feed.config(text="⚠️ Въведи правилно число (напр. 5 или 6.6)!", fg="#e1b12c")

        btn_school_check = tk.Button(action_frame, text="Провери Отговора ✅", font=self.font_btn, bg=self.col_btn_eq,
                                     fg=self.col_text, bd=0, command=check_school_answer)
        btn_school_check.pack(side=tk.LEFT, padx=10)

        btn_school_gen = tk.Button(school_win, text="Генерирай учебна задача 📖", font=self.font_btn,
                                   bg=self.col_btn_school, fg="#000000", bd=0, command=generate_school_problem)
        btn_school_gen.pack(pady=15, ipady=4)

        lbl_school_feed.pack(pady=10)
        lbl_school_stats.pack(side=tk.BOTTOM, pady=15)

        generate_school_problem()

    def on_calc_btn_click(self, char):
        current_disp = self.display_var.get()
        if current_disp in ["Грешка", "Деление на 0"]:
            if char != 'C': self.display_var.set("0")
            self.expression = ""
            self.history_var.set("")

        if char == 'C':
            self.calc_clear()
        elif char == '⌫':
            self.calc_backspace()
        elif char == '=':
            self.calc_calculate()
        elif char == '√':
            self.apply_unary_op('sqrt')
        elif char == 'x²':
            self.apply_unary_op('square')
        elif char == 'PI':
            self.calc_press_key(str(math.pi))
        else:
            if char in "+-*/()" and self.expression:
                self.history_var.set(self.expression + " " + char)
            self.calc_press_key(char)

    def calc_press_key(self, char):
        if self.display_var.get() == "0" and char not in "+-*/.()": self.expression = ""
        self.expression += str(char)
        self.display_var.set(self.expression)

    def calc_clear(self):
        self.expression = ""
        self.display_var.set("0")
        self.history_var.set("")

    def calc_backspace(self):
        self.expression = self.expression[:-1]
        if self.expression == "":
            self.display_var.set("0")
        else:
            self.display_var.set(self.expression)

    def calc_calculate(self):
        if not self.expression: return
        try:
            result = eval(self.expression)
            self.history_var.set(self.expression + " = ")
            if result == int(result): result = int(result)
            self.display_var.set(str(result))
            self.expression = str(result)
        except ZeroDivisionError:
            self.display_var.set("Деление на 0")
            self.expression = ""
        except Exception:
            self.display_var.set("Грешка")
            self.expression = ""

    def apply_unary_op(self, op_type):
        try:
            current_val = float(eval(self.display_var.get()))
            if op_type == 'sqrt':
                if current_val < 0: raise ValueError
                res = math.sqrt(current_val)
                self.history_var.set(f"√({current_val}) = ")
            elif op_type == 'square':
                res = current_val ** 2
                self.history_var.set(f"sqr({current_val}) = ")

            if res == int(res): res = int(res)
            self.display_var.set(str(res))
            self.expression = str(res)
        except Exception:
            self.display_var.set("Грешка")
            self.expression = ""

    def generate_quick_problem(self):
        operators = ['+', '-', '*']
        op = random.choice(operators)
        num1 = random.randint(10, 99)
        num2 = random.randint(10, 99) if op != '*' else random.randint(2, 12)
        if op == '*': num1 = random.randint(2, 12)
        if op == '-' and num1 < num2: num1, num2 = num2, num1

        self.lbl_problem.config(text=f"{num1} {op} {num2} = ?")
        self.current_problem_answer = eval(f"{num1} {op} {num2}")

        self.entry_quiz.delete(0, tk.END)
        self.entry_quiz.config(bg=self.col_display)
        self.lbl_feedback.config(text="", bg=self.col_panel)
        self.entry_quiz.focus()

    def check_quiz_answer(self):
        if self.current_problem_answer is None: return
        try:
            user_input = int(self.entry_quiz.get().strip())
            if user_input == self.current_problem_answer:
                self.lbl_feedback.config(text="ПРАВИЛНО! 🎉", fg="#2ecc71")
                self.entry_quiz.config(bg="#1c5c2d")
                self.stat_correct += 1
                self.stat_streak += 1
            else:
                self.lbl_feedback.config(text=f"ГРЕШНО! ❌ Отговор: {self.current_problem_answer}", fg="#ff4757")
                self.entry_quiz.config(bg="#5c1c1c")
                self.stat_wrong += 1
                self.stat_streak = 0
            self.lbl_stats.config(
                text=f"Правилни: {self.stat_correct} | Грешни: {self.stat_wrong} | Серия: {self.stat_streak}")
        except ValueError:
            self.lbl_feedback.config(text="⚠️ Въведи число!", fg="#ff9f43")

    def handle_keyboard(self, event):
        if self.root.focus_get() == self.entry_quiz:
            if event.keysym == "Return": self.check_quiz_answer()
            return
        char = event.char
        key = event.keysym
        if char in "0123456789.+-*/()":
            self.calc_press_key(char)
        elif key == "Return":
            self.calc_calculate()
        elif key == "BackSpace":
            self.calc_backspace()
        elif key == "Escape":
            self.calc_clear()


if __name__ == "__main__":
    root = tk.Tk()
    app = ModernCalculatorApp(root)
    root.mainloop()