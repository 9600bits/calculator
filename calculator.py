import tkinter as tk
from tkinter import font
import math

class RoundedButton(tk.Canvas):
    """圆角按钮组件"""
    def __init__(self, parent, text, command, bg_color, fg_color, hover_color, width, height, btn_font):
        tk.Canvas.__init__(self, parent, width=width, height=height,
                          bg=parent.cget('bg'), highlightthickness=0)
        self.command = command
        self.bg_color = bg_color
        self.fg_color = fg_color
        self.hover_color = hover_color
        self.text = text

        # 绘制圆角矩形
        self.rect = self.create_rounded_rect(2, 2, width-2, height-2,
                                              radius=15, fill=bg_color, outline="")

        # 添加文字
        self.text_id = self.create_text(width//2, height//2,
                                        text=text, fill=fg_color,
                                        font=btn_font)

        # 绑定事件
        self.bind("<Button-1>", self.on_click)
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)

    def create_rounded_rect(self, x1, y1, x2, y2, radius=25, **kwargs):
        """创建圆角矩形"""
        points = [
            x1+radius, y1,
            x1+radius, y1,
            x2-radius, y1,
            x2-radius, y1,
            x2, y1,
            x2, y1+radius,
            x2, y1+radius,
            x2, y2-radius,
            x2, y2-radius,
            x2, y2,
            x2-radius, y2,
            x2-radius, y2,
            x1+radius, y2,
            x1+radius, y2,
            x1, y2,
            x1, y2-radius,
            x1, y2-radius,
            x1, y1+radius,
            x1, y1+radius,
            x1, y1
        ]
        return self.create_polygon(points, smooth=True, **kwargs)

    def on_click(self, event):
        self.command()

    def on_enter(self, event):
        self.itemconfig(self.rect, fill=self.hover_color)
        self.configure(cursor="hand2")

    def on_leave(self, event):
        self.itemconfig(self.rect, fill=self.bg_color)
        self.configure(cursor="")

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("计算器")
        self.root.resizable(False, False)

        # 现代化配色方案
        self.bg_color = "#0a0a0a"
        self.display_bg = "#1a1a1a"
        self.number_bg = "#2d2d2d"
        self.operator_bg = "#ff9f0a"
        self.function_bg = "#505050"
        self.text_color = "#ffffff"
        self.secondary_text = "#a0a0a0"

        self.root.configure(bg=self.bg_color)

        self.expression = ""
        self.history_expression = ""
        self.result_var = tk.StringVar()
        self.history_var = tk.StringVar()
        self.result_var.set("0")
        self.history_var.set("")

        # 科学计算器模式标志
        self.scientific_mode = False

        # 存储按钮框架的引用
        self.button_frame = None

        self.create_widgets()

    def create_widgets(self):
        # 显示区域
        display_frame = tk.Frame(self.root, bg=self.display_bg, highlightthickness=0)
        display_frame.pack(expand=True, fill="both", padx=15, pady=(15, 10))

        # 历史表达式显示
        history_font = font.Font(family="Segoe UI", size=16, weight="normal")
        history_label = tk.Label(
            display_frame,
            textvariable=self.history_var,
            font=history_font,
            bg=self.display_bg,
            fg=self.secondary_text,
            anchor="e",
            padx=15
        )
        history_label.pack(fill="x", pady=(15, 5))

        # 结果显示
        result_font = font.Font(family="Segoe UI", size=52, weight="normal")
        result_label = tk.Label(
            display_frame,
            textvariable=self.result_var,
            font=result_font,
            bg=self.display_bg,
            fg=self.text_color,
            anchor="e",
            padx=15
        )
        result_label.pack(fill="both", expand=True, pady=(5, 20))

        # 模式切换按钮
        toggle_frame = tk.Frame(self.root, bg=self.bg_color)
        toggle_frame.pack(padx=15, pady=(0, 10))

        toggle_font = font.Font(family="Segoe UI", size=14, weight="normal")
        toggle_btn = RoundedButton(
            toggle_frame,
            text="科学",
            command=self.toggle_mode,
            bg_color=self.function_bg,
            fg_color=self.text_color,
            hover_color="#606060",
            width=100,
            height=40,
            btn_font=toggle_font
        )
        toggle_btn.pack()

        self.toggle_btn = toggle_btn

        # 创建标准模式按钮
        self.create_standard_buttons()

    def create_standard_buttons(self):
        """创建标准计算器按钮"""
        if self.button_frame:
            self.button_frame.destroy()

        self.root.geometry("380x620")

        # 按钮区域
        self.button_frame = tk.Frame(self.root, bg=self.bg_color)
        self.button_frame.pack(padx=15, pady=(0, 15))

        # 按钮布局
        buttons = [
            ['C', '⌫', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['±', '0', '.', '=']
        ]

        button_font = font.Font(family="Segoe UI", size=22, weight="normal")

        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                # 确定按钮颜色
                if btn_text in ['C', '⌫', '%', '±']:
                    bg = self.function_bg
                    hover = "#606060"
                elif btn_text in ['÷', '×', '-', '+', '=']:
                    bg = self.operator_bg
                    hover = "#ffb143"
                else:
                    bg = self.number_bg
                    hover = "#3d3d3d"

                # 创建圆角按钮
                btn = RoundedButton(
                    self.button_frame,
                    text=btn_text,
                    command=lambda x=btn_text: self.on_button_click(x),
                    bg_color=bg,
                    fg_color=self.text_color,
                    hover_color=hover,
                    width=80,
                    height=70,
                    btn_font=button_font
                )

                btn.grid(row=i, column=j, padx=4, pady=4)

        # 配置网格权重
        for i in range(5):
            self.button_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            self.button_frame.grid_columnconfigure(j, weight=1)

    def create_scientific_buttons(self):
        """创建科学计算器按钮"""
        if self.button_frame:
            self.button_frame.destroy()

        self.root.geometry("680x620")

        # 按钮区域
        self.button_frame = tk.Frame(self.root, bg=self.bg_color)
        self.button_frame.pack(padx=15, pady=(0, 15))

        # 科学计算器按钮布局
        buttons = [
            ['sin', 'cos', 'tan', 'C', '⌫', '%', '÷'],
            ['ln', 'log', 'π', '7', '8', '9', '×'],
            ['√', 'x²', 'xʸ', '4', '5', '6', '-'],
            ['(', ')', 'e', '1', '2', '3', '+'],
            ['1/x', 'n!', '|x|', '±', '0', '.', '=']
        ]

        button_font = font.Font(family="Segoe UI", size=18, weight="normal")

        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                # 确定按钮颜色
                if btn_text in ['C', '⌫', '%', '±', '(', ')', '|x|', '1/x', 'n!']:
                    bg = self.function_bg
                    hover = "#606060"
                elif btn_text in ['÷', '×', '-', '+', '=']:
                    bg = self.operator_bg
                    hover = "#ffb143"
                elif btn_text in ['sin', 'cos', 'tan', 'ln', 'log', 'π', '√', 'x²', 'xʸ', 'e']:
                    bg = "#1a5f7a"
                    hover = "#2a7f9a"
                else:
                    bg = self.number_bg
                    hover = "#3d3d3d"

                # 创建圆角按钮
                btn = RoundedButton(
                    self.button_frame,
                    text=btn_text,
                    command=lambda x=btn_text: self.on_button_click(x),
                    bg_color=bg,
                    fg_color=self.text_color,
                    hover_color=hover,
                    width=85,
                    height=70,
                    btn_font=button_font
                )

                btn.grid(row=i, column=j, padx=3, pady=4)

        # 配置网格权重
        for i in range(5):
            self.button_frame.grid_rowconfigure(i, weight=1)
        for j in range(7):
            self.button_frame.grid_columnconfigure(j, weight=1)

    def toggle_mode(self):
        """切换计算器模式"""
        self.scientific_mode = not self.scientific_mode

        if self.scientific_mode:
            self.create_scientific_buttons()
            self.toggle_btn.itemconfig(self.toggle_btn.text_id, text="标准")
        else:
            self.create_standard_buttons()
            self.toggle_btn.itemconfig(self.toggle_btn.text_id, text="科学")

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.history_expression = ""
            self.result_var.set("0")
            self.history_var.set("")
        elif char == '⌫':
            self.expression = self.expression[:-1]
            self.result_var.set(self.expression if self.expression else "0")
        elif char == '=':
            try:
                self.history_expression = self.expression
                calc_expr = self.expression.replace('×', '*').replace('÷', '/')
                calc_expr = calc_expr.replace('π', str(math.pi))
                calc_expr = calc_expr.replace('e', str(math.e))

                result = eval(calc_expr)
                if isinstance(result, float):
                    if result.is_integer():
                        result = int(result)
                    else:
                        result = round(result, 10)
                        result_str = f"{result:.10f}".rstrip('0').rstrip('.')
                        result = float(result_str) if '.' in result_str else int(float(result_str))

                self.history_var.set(self.history_expression + " =")
                self.result_var.set(str(result))
                self.expression = str(result)
            except:
                self.result_var.set("错误")
                self.history_var.set("")
                self.expression = ""
        elif char == '±':
            if self.expression and self.expression != "0":
                if self.expression[0] == '-':
                    self.expression = self.expression[1:]
                else:
                    self.expression = '-' + self.expression
                self.result_var.set(self.expression)
        elif char == 'sin':
            self.apply_function('math.sin(math.radians(', '))')
        elif char == 'cos':
            self.apply_function('math.cos(math.radians(', '))')
        elif char == 'tan':
            self.apply_function('math.tan(math.radians(', '))')
        elif char == 'ln':
            self.apply_function('math.log(', ')')
        elif char == 'log':
            self.apply_function('math.log10(', ')')
        elif char == '√':
            self.apply_function('math.sqrt(', ')')
        elif char == 'x²':
            if self.expression:
                self.expression = f"({self.expression})**2"
                self.result_var.set(self.expression)
        elif char == 'xʸ':
            self.expression += '**'
            self.result_var.set(self.expression)
        elif char == 'π':
            self.expression += 'π'
            self.result_var.set(self.expression)
        elif char == 'e':
            self.expression += 'e'
            self.result_var.set(self.expression)
        elif char == '1/x':
            if self.expression:
                self.expression = f"1/({self.expression})"
                self.result_var.set(self.expression)
        elif char == 'n!':
            if self.expression:
                self.apply_function('math.factorial(int(', '))')
        elif char == '|x|':
            if self.expression:
                self.apply_function('abs(', ')')
        else:
            if self.history_expression and char not in ['÷', '×', '-', '+', '%', '(', ')']:
                self.expression = ""
                self.history_expression = ""
                self.history_var.set("")

            if len(self.expression) < 50:
                self.expression += char
                self.result_var.set(self.expression)

    def apply_function(self, func_start, func_end):
        """应用数学函数"""
        if self.expression:
            try:
                calc_expr = self.expression.replace('×', '*').replace('÷', '/')
                calc_expr = calc_expr.replace('π', str(math.pi))
                calc_expr = calc_expr.replace('e', str(math.e))
                result = eval(func_start + calc_expr + func_end)

                if isinstance(result, float):
                    if result.is_integer():
                        result = int(result)
                    else:
                        result = round(result, 10)
                        result_str = f"{result:.10f}".rstrip('0').rstrip('.')
                        result = float(result_str) if '.' in result_str else int(float(result_str))

                self.expression = str(result)
                self.result_var.set(self.expression)
            except:
                self.result_var.set("错误")
                self.expression = ""

if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()

