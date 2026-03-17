#Programdor: Fausto Dala
#Foi apresentado no dia 18/02/2026
#Pela Escola Luz Da Sabedoria
#Pelo Professor Edvanio
#================================
#  Projecto Completo 
#================================
import tkinter as tk
from tkinter import messagebox
import math
import re

# ==============================
# CONFIGURAÇÃO DA JANELA
# ==============================
janela = tk.Tk()
janela.title("Calculadora Científica python")
janela.title("Fausto Dala")
janela.geometry("400x500")
janela.resizable(False, False)

entrada = tk.Entry(janela, font=("Arial", 22), justify="right")
entrada.grid(row=0, column=0, columnspan=5, padx=10, pady=15)

# ==============================
# VARIÁVEIS DE CONTROLO
# ==============================
modo_graus = True
modo_inv = False

# Declarar botões como globais
botao_inv = None
botao_deg = None
botao_sin = None
botao_cos = None
botao_tan = None
botao_ln = None
botao_log = None

# ==============================
# FUNÇÕES BÁSICAS
# ==============================

def inserir(valor):
    entrada.insert(tk.END, valor)

def limpar():
    entrada.delete(0, tk.END)

def apagar():
    texto = entrada.get()
    entrada.delete(0, tk.END)
    entrada.insert(0, texto[:-1])

# ==============================
# MODO DEG / RAD
# ==============================

def mudar_modo_deg_rad():
    global modo_graus
    modo_graus = not modo_graus
    botao_deg.config(text="DEG" if modo_graus else "RAD")

# ==============================
# BOTÃO INV (INVERTER FUNÇÕES)
# ==============================

def inverter_funcoes():
    global modo_inv
    modo_inv = not modo_inv

    if modo_inv:
        botao_inv.config(bg="yellow")

        botao_sin.config(text="sin⁻¹", command=lambda: inserir("sin⁻¹("))
        botao_cos.config(text="cos⁻¹", command=lambda: inserir("cos⁻¹("))
        botao_tan.config(text="tan⁻¹", command=lambda: inserir("tan⁻¹("))

        botao_ln.config(text="eˣ", command=lambda: inserir("exp("))
        botao_log.config(text="10ˣ", command=lambda: inserir("10**"))

    else:
        botao_inv.config(bg="SystemButtonFace")

        botao_sin.config(text="sin", command=lambda: inserir("sin("))
        botao_cos.config(text="cos", command=lambda: inserir("cos("))
        botao_tan.config(text="tan", command=lambda: inserir("tan("))

        botao_ln.config(text="ln", command=lambda: inserir("ln("))
        botao_log.config(text="log", command=lambda: inserir("log("))

# ==============================
# FUNÇÃO CALCULAR (CORRIGIDA)
# ==============================

def calcular():
    try:
        expr = entrada.get()

        # -------- π --------
        expr = expr.replace("π", "math.pi")

        # -------- LOG E EXP --------
        expr = expr.replace("exp(", "math.exp(")
        expr = expr.replace("log(", "math.log10(")
        expr = expr.replace("ln(", "math.log(")

        # -------- TRIGONOMETRIA --------
        if modo_graus:
            expr = expr.replace("sin(", "math.sin(math.radians(")
            expr = expr.replace("cos(", "math.cos(math.radians(")
            expr = expr.replace("tan(", "math.tan(math.radians(")

            expr = expr.replace("sin⁻¹(", "math.degrees(math.asin(")
            expr = expr.replace("cos⁻¹(", "math.degrees(math.acos(")
            expr = expr.replace("tan⁻¹(", "math.degrees(math.atan(")

            expr += ")" * expr.count("math.radians(")
            expr += ")" * expr.count("math.degrees(")

        else:
            expr = expr.replace("sin(", "math.sin(")
            expr = expr.replace("cos(", "math.cos(")
            expr = expr.replace("tan(", "math.tan(")

            expr = expr.replace("sin⁻¹(", "math.asin(")
            expr = expr.replace("cos⁻¹(", "math.acos(")
            expr = expr.replace("tan⁻¹(", "math.atan(")

        # -------- OUTROS --------
        expr = expr.replace("√(", "math.sqrt(")
        expr = expr.replace("^", "**")

        # -------- CONSTANTE e --------
        expr = re.sub(r'\be\b', 'math.e', expr)

        resultado = eval(expr, {"__builtins__": None}, {"math": math})

        entrada.delete(0, tk.END)
        entrada.insert(0, resultado)

    except Exception as erro:
        messagebox.showerror("Erro", f"Expressão inválida:\n{str(erro)}")


# ==============================
# FUNÇÕES EXTRA
# ==============================

def fatorial():
    try:
        valor = int(entrada.get())
        resultado = math.factorial(valor)
        entrada.delete(0, tk.END)
        entrada.insert(0, resultado)
    except:
        messagebox.showerror("Erro", "Fatorial inválido")

def porcentagem():
    try:
        valor = float(entrada.get())
        entrada.delete(0, tk.END)
        entrada.insert(0, valor / 100)
    except:
        messagebox.showerror("Erro", "Erro na porcentagem")

# ==============================
# CRIAÇÃO DOS BOTÕES
# ==============================

botoes = [
    ("INV", inverter_funcoes), ("DEG", mudar_modo_deg_rad), ("x!", fatorial), ("C", limpar), ("⌫", apagar),
    ("sin", lambda: inserir("sin(")), ("cos", lambda: inserir("cos(")), ("tan", lambda: inserir("tan(")), ("%", porcentagem), ("π", lambda: inserir("π")),
    ("ln", lambda: inserir("ln(")), ("log", lambda: inserir("log(")), ("xʸ", lambda: inserir("^")), ("x²", lambda: inserir("**2")), ("+", lambda: inserir("+")),
    ("(", lambda: inserir("(")), ("7", lambda: inserir("7")), ("8", lambda: inserir("8")), ("9", lambda: inserir("9")), ("÷", lambda: inserir("/")),
    (")", lambda: inserir(")")), ("4", lambda: inserir("4")), ("5", lambda: inserir("5")), ("6", lambda: inserir("6")), ("×", lambda: inserir("*")),
    ("√", lambda: inserir("√(")), ("1", lambda: inserir("1")), ("2", lambda: inserir("2")), ("3", lambda: inserir("3")), ("−", lambda: inserir("-")),
    (",", lambda: inserir(".")), ("0", lambda: inserir("0")), ("00", lambda: inserir("00")),("e", lambda: inserir("e")), ("=", calcular),
]

linha = 1
coluna = 0

for texto, comando in botoes:
    # Definir cores padrão
    cor_fundo = "#f1f3f4"  # Cinza claro (Números)
    cor_texto = "black"

    # Colorir por categoria
    if texto in ["C", "⌫"]:
        cor_fundo = "#f28b82"  # Vermelho suave
    elif texto == "=":
        cor_fundo = "#4285f4"  # Azul Google
        cor_texto = "white"
    elif texto in ["+", "−", "×", "÷", "%"]:
        cor_fundo = "#dadce0"  # Cinza médio
    elif texto in ["sin", "cos", "tan", "ln", "log", "π", "e", "INV", "DEG", "x!", "xʸ", "x²", "√"]:
        cor_fundo = "#dfe1e5"  # Cinza azulado (Científicos)
        cor_texto = "#202124"

    # Criar o botão com as cores definidas
    botao = tk.Button(
        janela, 
        text=texto, 
        width=7, 
        height=2, 
        command=comando,
        bg=cor_fundo,
        fg=cor_texto,
        font=("Arial", 10, "bold"),
        relief="flat"
    )
    
    botao.grid(row=linha, column=coluna, padx=3, pady=3)

    # Atribuir referências globais aos botões
    if texto == "INV": botao_inv = botao
    if texto == "DEG": botao_deg = botao
    if texto == "sin": botao_sin = botao
    if texto == "cos": botao_cos = botao
    if texto == "tan": botao_tan = botao
    if texto == "ln": botao_ln = botao
    if texto == "log": botao_log = botao

    coluna += 1
    if coluna == 5:
        coluna = 0
        linha += 1

janela.configure(bg="white")
janela.mainloop()