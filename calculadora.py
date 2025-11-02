import customtkinter as ctk
import math

class Calculadora(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Calculadora Científica")
        self.geometry("400x680")
        self.resizable(False, False)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.expression = ""

        # Pantalla de la calculadora
        self.display_var = ctk.StringVar()
        self.display = ctk.CTkEntry(self, textvariable=self.display_var, font=("Helvetica", 48), border_width=0, justify="right", state="readonly")
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="nsew")

        # Configuración de la cuadrícula
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)
        self.grid_rowconfigure((1, 2, 3, 4, 5, 6, 7), weight=1)

        # Botones de la calculadora
        buttons = [
            ('(', 1, 0), (')', 1, 1), ('^', 1, 2), ('C', 1, 3),
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('/', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('*', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('-', 4, 3),
            ('0', 5, 0), ('.', 5, 1), ('=', 5, 2), ('+', 5, 3),
            ('sin', 6, 0), ('cos', 6, 1), ('tan', 6, 2), ('sqrt', 6, 3),
            ('log10', 7, 0), ('ln', 7, 1), ('pi', 7, 2), ('e', 7, 3)
        ]

        # Crear y posicionar los botones
        for (text, row, col) in buttons:
            self.create_button(text, row, col)

    def create_button(self, text, row, col):
        button = ctk.CTkButton(self, text=text, font=("Helvetica", 24), command=lambda t=text: self.on_button_click(t))
        button.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

        if text == 'C':
            button.configure(fg_color="#DB3E3E", hover_color="#C93838")
        elif text == '=':
            button.configure(fg_color="#2A9D8F", hover_color="#268D81")
        elif text in ('sin', 'cos', 'tan', 'sqrt', 'log10', 'ln', '^', '(', ')'):
            button.configure(fg_color="#4F4F4F", hover_color="#5E5E5E")

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
        elif char == '=':
            self.calculate()
        elif char in ('sin', 'cos', 'tan', 'sqrt', 'log10', 'ln'):
            self.expression += char + "("
        else:
            self.expression += str(char)

        self.display_var.set(self.expression)

    def calculate(self):
        try:
            expression_to_eval = self.expression.replace('^', '**').replace('ln', 'log')

            safe_dict = {
                'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
                'sqrt': math.sqrt, 'log10': math.log10, 'log': math.log,
                'pi': math.pi, 'e': math.e
            }

            result = eval(expression_to_eval, {"__builtins__": None}, safe_dict)
            self.expression = str(result)
        except Exception as e:
            self.expression = "Error"

        self.display_var.set(self.expression)

if __name__ == "__main__":
    app = Calculadora()
    app.mainloop()
