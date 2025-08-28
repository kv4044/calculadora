import customtkinter as ctk

width_button = 80
height_button = 40

def inserir_valor(valor):
    display.insert("end", valor)

def calcular():
    expressao = display.get()
    expressao = expressao.replace("÷", "/")
    expressao = expressao.replace("×", "*")
    expressao = expressao.replace("%", "/100")
    try:
        resultado = eval(expressao)
        display.delete(0, "end")
        display.insert(0, str(resultado))
    except ZeroDivisionError:
        display.delete(0, "end")
        display.insert(0, "Impossivel dividir por zero")
    except SyntaxError:
        display.delete(0, "end")
        display.insert(0, "Erro de sintaxe")
    except Exception as e:
        display.delete(0, "end")
        display.insert(0, "Erro" + str(e))

def clear():
    nums = display.get()
    display.delete(len(nums)-1, "end")

def All_Clear():
    display.delete(0, "end")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

app = ctk.CTk()
app.title("Calculadora")
app.geometry("380x41 0")

display = ctk.CTkEntry(app, width=350, height=40)
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

button_1 = ctk.CTkButton(app, text="1", width=width_button, height=height_button, command=lambda: inserir_valor("1"))
button_1.grid(row=1, column=0, padx=5, pady=15)

button_2 = ctk.CTkButton(app, text="2", width=width_button, height=height_button, command=lambda: inserir_valor("2"))
button_2.grid(row=1, column=1, padx=5, pady=15)

button_3 = ctk.CTkButton(app, text="3", width=width_button, height=height_button, command=lambda: inserir_valor("3"))
button_3.grid(row=1, column=2, padx=5, pady=15)

button_4 = ctk.CTkButton(app, text="4", width=width_button, height=height_button, command=lambda: inserir_valor("4"))
button_4.grid(row=2, column=0, padx=5, pady=15)

button_5 = ctk.CTkButton(app, text="5", width=width_button, height=height_button, command=lambda: inserir_valor("5"))
button_5.grid(row=2, column=1, padx=5, pady=15)

button_6 = ctk.CTkButton(app, text="6", width=width_button, height=height_button, command=lambda: inserir_valor("6"))
button_6.grid(row=2, column=2, padx=5, pady=15)

button_7 = ctk.CTkButton(app, text="7", width=width_button, height=height_button, command=lambda: inserir_valor("7"))
button_7.grid(row=3, column=0, padx=5, pady=15)

button_8 = ctk.CTkButton(app, text="8", width=width_button, height=height_button, command=lambda: inserir_valor("8"))
button_8.grid(row=3, column=1, padx=5, pady=15)

button_9 = ctk.CTkButton(app, text="9", width=width_button, height=height_button, command=lambda: inserir_valor("9"))
button_9.grid(row=3, column=2, padx=5, pady=15)

button_0 = ctk.CTkButton(app, text="0", width=width_button, height=height_button, command=lambda: inserir_valor("0"))
button_0.grid(row=4, column=1, padx=5, pady=15)

button_equal = ctk.CTkButton(app, text="=", width=width_button, height=height_button, command=calcular)
button_equal.grid(row=5, column=2, columnspan=2, sticky="nsew", padx=5, pady=15)

button_c = ctk.CTkButton(app, text="C", width=width_button, height=height_button, command=clear)
button_c.grid(row=4, column=0, padx=5, pady=15)

button_ac = ctk.CTkButton(app, text="AC", width=width_button, height=height_button, command=All_Clear)
button_ac.grid(row=4, column=2, padx=5, pady=15)

button_plus = ctk.CTkButton(app, text="+", width=width_button, height=height_button, command=lambda: inserir_valor(" + "))
button_plus.grid(row=1, column=3, padx=5, pady=15)

button_minus = ctk.CTkButton(app, text="-", width=width_button, height=height_button, command=lambda: inserir_valor(" - "))
button_minus.grid(row=2, column=3, padx=5, pady=15)

button_times = ctk.CTkButton(app, text="×", width=width_button, height=height_button, command=lambda: inserir_valor(" × "))
button_times.grid(row=3, column=3, padx=5, pady=15)

button_divided = ctk.CTkButton(app, text="÷", width=width_button, height=height_button, command=lambda: inserir_valor(" ÷ "))
button_divided.grid(row=4, column=3, padx=5, pady=15)  

button_decimal = ctk.CTkButton(app, text=".", width=width_button, height=height_button, command=lambda: inserir_valor("."))
button_decimal.grid(row=5, column=1, padx=5, pady=15)

button_percent = ctk.CTkButton(app, text="%", width=width_button, height=height_button, command=lambda: inserir_valor("%"))
button_percent.grid(row=5, column=0, padx=5, pady=15)

app.mainloop()
