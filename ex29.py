import customtkinter as ctk
from tkinter import messagebox
import sqlite3

# ==========================
# BANCO DE DADOS
# ==========================

conexao = sqlite3.connect("empresa.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    endereco TEXT NOT NULL,
    cidade TEXT NOT NULL,
    uf TEXT NOT NULL,
    telefone TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

conexao.commit()

# ==========================
# FUNÇÕES
# ==========================

def limpar_campos():
    entry_id.delete(0, "end")
    entry_nome.delete(0, "end")
    entry_endereco.delete(0, "end")
    entry_cidade.delete(0, "end")
    entry_uf.delete(0, "end")
    entry_telefone.delete(0, "end")
    entry_email.delete(0, "end")

def cadastrar():
    nome = entry_nome.get()
    endereco = entry_endereco.get()
    cidade = entry_cidade.get()
    uf = entry_uf.get()
    telefone = entry_telefone.get()
    email = entry_email.get()

    if not nome:
        messagebox.showerror("Erro", "Informe o nome.")
        return

    cursor.execute("""
        INSERT INTO clientes
        (nome,endereco,cidade,uf,telefone,email)
        VALUES (?,?,?,?,?,?)
    """, (nome, endereco, cidade, uf, telefone, email))

    conexao.commit()

    messagebox.showinfo("Sucesso", "Cliente cadastrado!")
    listar()
    limpar_campos()

def listar():

    textbox.delete("1.0", "end")

    cursor.execute("SELECT * FROM clientes")

    clientes = cursor.fetchall()

    for cliente in clientes:
        texto = (
            f"ID: {cliente[0]}\n"
            f"Nome: {cliente[1]}\n"
            f"Endereço: {cliente[2]}\n"
            f"Cidade: {cliente[3]}\n"
            f"UF: {cliente[4]}\n"
            f"Telefone: {cliente[5]}\n"
            f"Email: {cliente[6]}\n"
            f"{'-'*40}\n"
        )

        textbox.insert("end", texto)

def buscar():

    try:
        id_cliente = int(entry_id.get())
    except:
        messagebox.showerror("Erro", "Informe um ID válido.")
        return

    cursor.execute(
        "SELECT * FROM clientes WHERE id=?",
        (id_cliente,)
    )

    cliente = cursor.fetchone()

    if cliente:

        limpar_campos()

        entry_id.insert(0, cliente[0])
        entry_nome.insert(0, cliente[1])
        entry_endereco.insert(0, cliente[2])
        entry_cidade.insert(0, cliente[3])
        entry_uf.insert(0, cliente[4])
        entry_telefone.insert(0, cliente[5])
        entry_email.insert(0, cliente[6])

    else:
        messagebox.showwarning("Aviso", "Cliente não encontrado.")

def alterar():

    try:
        id_cliente = int(entry_id.get())
    except:
        messagebox.showerror("Erro", "Informe um ID válido.")
        return

    cursor.execute("""
        UPDATE clientes
        SET nome=?,
            endereco=?,
            cidade=?,
            uf=?,
            telefone=?,
            email=?
        WHERE id=?
    """, (
        entry_nome.get(),
        entry_endereco.get(),
        entry_cidade.get(),
        entry_uf.get(),
        entry_telefone.get(),
        entry_email.get(),
        id_cliente
    ))

    conexao.commit()

    messagebox.showinfo("Sucesso", "Cliente alterado!")
    listar()
    limpar_campos()

def excluir():

    try:
        id_cliente = int(entry_id.get())
    except:
        messagebox.showerror("Erro", "Informe um ID válido.")
        return

    cursor.execute(
        "DELETE FROM clientes WHERE id=?",
        (id_cliente,)
    )

    conexao.commit()

    messagebox.showinfo("Sucesso", "Cliente excluído!")

    listar()
    limpar_campos()

# ==========================
# JANELA
# ==========================

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.title("CRUD DE CLIENTES")
janela.geometry("900x700")

titulo = ctk.CTkLabel(
    janela,
    text="Cadastro de Clientes",
    font=("Arial", 24, "bold")
)
titulo.pack(pady=10)

entry_id = ctk.CTkEntry(janela, placeholder_text="ID")
entry_id.pack(pady=5)

entry_nome = ctk.CTkEntry(janela, width=400,
                          placeholder_text="Nome")
entry_nome.pack(pady=5)

entry_endereco = ctk.CTkEntry(janela, width=400,
                              placeholder_text="Endereço")
entry_endereco.pack(pady=5)

entry_cidade = ctk.CTkEntry(janela, width=400,
                            placeholder_text="Cidade")
entry_cidade.pack(pady=5)

entry_uf = ctk.CTkEntry(janela, width=400,
                        placeholder_text="UF")
entry_uf.pack(pady=5)

entry_telefone = ctk.CTkEntry(janela, width=400,
                              placeholder_text="Telefone")
entry_telefone.pack(pady=5)

entry_email = ctk.CTkEntry(janela, width=400,
                           placeholder_text="Email")
entry_email.pack(pady=5)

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
    width=800,
    height=250
)
textbox.pack(pady=20)

listar()

janela.mainloop()

conexao.close()