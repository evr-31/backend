import customtkinter as ctk
from tkinter import messagebox

produtos = []

# Janela para cadastrar produto
def abrir_cadastro():

    janela_cadastro = ctk.CTkToplevel(janela)
    janela_cadastro.title("Cadastro de Produto")
    janela_cadastro.geometry("300x250")

    janela_cadastro.grab_set()  # torna modal

    ctk.CTkLabel(
        janela_cadastro,
        text="Nome do Produto"
    ).pack(pady=5)

    entry_nome = ctk.CTkEntry(janela_cadastro)
    entry_nome.pack(pady=5)

    ctk.CTkLabel(
        janela_cadastro,
        text="Preço"
    ).pack(pady=5)

    entry_preco = ctk.CTkEntry(janela_cadastro)
    entry_preco.pack(pady=5)

    def salvar():
        nome = entry_nome.get().strip()
        preco_texto = entry_preco.get().strip()

        if not nome or not preco_texto:
            messagebox.showerror(
                "Erro",
                "Preencha todos os campos!"
            )
            return

        try:
            preco = float(preco_texto)

            if preco < 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Erro",
                "Preço inválido!"
            )
            return

        produtos.append({
            "nome": nome,
            "preco": preco
        })

        messagebox.showinfo(
            "Sucesso",
            "Produto cadastrado!"
        )

        janela_cadastro.destroy()

    ctk.CTkButton(
        janela_cadastro,
        text="Salvar",
        command=salvar
    ).pack(pady=15)


# Janela para listar produtos
def listar_produtos():

    janela_lista = ctk.CTkToplevel(janela)
    janela_lista.title("Lista de Produtos")
    janela_lista.geometry("400x300")

    janela_lista.grab_set()  # torna modal

    textbox = ctk.CTkTextbox(
        janela_lista,
        width=350,
        height=220
    )
    textbox.pack(pady=10)

    if len(produtos) == 0:
        textbox.insert("end", "Nenhum produto cadastrado.")
    else:
        for i, produto in enumerate(produtos, start=1):
            texto = (
                f"{i} - {produto['nome']} "
                f"- R$ {produto['preco']:.2f}\n"
            )
            textbox.insert("end", texto)

    textbox.configure(state="disabled")


# Janela principal
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.title("Sistema de Produtos")
janela.geometry("400x250")

ctk.CTkLabel(
    janela,
    text="Cadastro de Produtos",
    font=("Arial", 20)
).pack(pady=20)

ctk.CTkButton(
    janela,
    text="Cadastrar Produto",
    command=abrir_cadastro
).pack(pady=10)

ctk.CTkButton(
    janela,
    text="Listar Produtos",
    command=listar_produtos
).pack(pady=10)

janela.mainloop()