import customtkinter as ctk
from tkinter import messagebox
import sqlite3


# BANCO DE DADOS

conexao = sqlite3.connect("veiculos.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS veiculos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    placa TEXT NOT NULL,
    proprietario TEXT NOT NULL,
    marca TEXT NOT NULL,
    modelo TEXT NOT NULL
)
""")

conexao.commit()

# ==========================
# FUNÇÕES
# ==========================

def limpar_campos():
    entry_id.delete(0, "end")
    entry_placa.delete(0, "end")
    entry_proprietario.delete(0, "end")
    entry_marca.delete(0, "end")
    entry_modelo.delete(0, "end")

def cadastrar():
    placa = entry_placa.get()
    proprietario = entry_proprietario.get()
    marca = entry_marca.get()
    modelo = entry_modelo.get()

    if placa == "" or proprietario == "" or marca == "" or modelo == "":
        messagebox.showerror(
            "Erro",
            "Preencha todos os campos!"
        )
        return

    cursor.execute("""
        INSERT INTO veiculos
        (placa, proprietario, marca, modelo)
        VALUES (?, ?, ?, ?)
    """, (placa, proprietario, marca, modelo))

    conexao.commit()

    messagebox.showinfo(
        "Sucesso",
        "Veículo cadastrado!"
    )

    listar()
    limpar_campos()

def listar():

    textbox.delete("1.0", "end")

    cursor.execute("SELECT * FROM veiculos")

    veiculos = cursor.fetchall()

    for veiculo in veiculos:

        texto = (
            f"ID: {veiculo[0]}\n"
            f"Placa: {veiculo[1]}\n"
            f"Proprietário: {veiculo[2]}\n"
            f"Marca: {veiculo[3]}\n"
            f"Modelo: {veiculo[4]}\n"
            f"{'-'*35}\n"
        )

        textbox.insert("end", texto)

def buscar():

    try:
        codigo = int(entry_id.get())
    except:
        messagebox.showerror(
            "Erro",
            "Digite um ID válido!"
        )
        return

    cursor.execute(
        "SELECT * FROM veiculos WHERE id=?",
        (codigo,)
    )

    veiculo = cursor.fetchone()

    if veiculo:

        limpar_campos()

        entry_id.insert(0, veiculo[0])
        entry_placa.insert(0, veiculo[1])
        entry_proprietario.insert(0, veiculo[2])
        entry_marca.insert(0, veiculo[3])
        entry_modelo.insert(0, veiculo[4])

    else:
        messagebox.showwarning(
            "Aviso",
            "Veículo não encontrado!"
        )

def alterar():

    try:
        codigo = int(entry_id.get())
    except:
        messagebox.showerror(
            "Erro",
            "Digite um ID válido!"
        )
        return

    cursor.execute("""
        UPDATE veiculos
        SET placa=?,
            proprietario=?,
            marca=?,
            modelo=?
        WHERE id=?
    """, (
        entry_placa.get(),
        entry_proprietario.get(),
        entry_marca.get(),
        entry_modelo.get(),
        codigo
    ))

    conexao.commit()

    messagebox.showinfo(
        "Sucesso",
        "Veículo alterado!"
    )

    listar()
    limpar_campos()

def excluir():

    try:
        codigo = int(entry_id.get())
    except:
        messagebox.showerror(
            "Erro",
            "Digite um ID válido!"
        )
        return

    cursor.execute(
        "DELETE FROM veiculos WHERE id=?",
        (codigo,)
    )

    conexao.commit()

    messagebox.showinfo(
        "Sucesso",
        "Veículo excluído!"
    )

    listar()
    limpar_campos()

# ==========================
# INTERFACE
# ==========================

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.title("Cadastro de Veículos")
janela.geometry("800x650")

titulo = ctk.CTkLabel(
    janela,
    text="Cadastro de Veículos",
    font=("Arial", 24, "bold")
)
titulo.pack(pady=10)

entry_id = ctk.CTkEntry(
    janela,
    placeholder_text="ID"
)
entry_id.pack(pady=5)

entry_placa = ctk.CTkEntry(
    janela,
    width=300,
    placeholder_text="Placa"
)
entry_placa.pack(pady=5)

entry_proprietario = ctk.CTkEntry(
    janela,
    width=300,
    placeholder_text="Proprietário"
)
entry_proprietario.pack(pady=5)

entry_marca = ctk.CTkEntry(
    janela,
    width=300,
    placeholder_text="Marca"
)
entry_marca.pack(pady=5)

entry_modelo = ctk.CTkEntry(
    janela,
    width=300,
    placeholder_text="Modelo"
)
entry_modelo.pack(pady=5)

frame_botoes = ctk.CTkFrame(janela)
frame_botoes.pack(pady=10)

ctk.CTkButton(
    frame_botoes,
    text="Cadastrar",
    command=cadastrar
).grid(row=0, column=0, padx=5)

ctk.CTkButton(
    frame_botoes,
    text="Buscar",
    command=buscar
).grid(row=0, column=1, padx=5)

ctk.CTkButton(
    frame_botoes,
    text="Alterar",
    command=alterar
).grid(row=0, column=2, padx=5)

ctk.CTkButton(
    frame_botoes,
    text="Excluir",
    command=excluir
).grid(row=0, column=3, padx=5)

ctk.CTkButton(
    frame_botoes,
    text="Listar",
    command=listar
).grid(row=0, column=4, padx=5)

textbox = ctk.CTkTextbox(
    janela,
    width=700,
    height=250
)
textbox.pack(pady=20)

listar()

janela.mainloop()

conexao.close()