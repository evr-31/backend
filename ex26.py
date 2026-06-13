import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

def calcular():
    try:
        valor1 = float(entrada1.get())
        valor2 = float(entrada2.get())

        resultado = valor1 + valor2

        label_resultado.configure(text=f"Resultado: {resultado}")
    except ValueError:
        label_resultado.configure(text="Digite valores válidos!")

janela = ctk.CTk()
janela.title("Calculadora de Soma")
janela.geometry("300x250")

titulo = ctk.CTkLabel(janela, text="Calculadora de Soma")
titulo.pack(pady=10)

entrada1 = ctk.CTkEntry(janela, placeholder_text="Primeiro valor")
entrada1.pack(pady=10)

entrada2 = ctk.CTkEntry(janela, placeholder_text="Segundo valor")
entrada2.pack(pady=10)

botao = ctk.CTkButton(janela, text="Somar", command=calcular)
botao.pack(pady=10)

label_resultado = ctk.CTkLabel(janela, text="Resultado:")
label_resultado.pack(pady=10)

janela.mainloop()