import customtkinter as ctk
from tkinter import messagebox

# Lista para armazenar os produtos
produtos = []

def cadastrar():
    nome = entry_nome.get().strip()
    preco_texto = entry_preco.get().strip()

    # Verificação de preenchimento
    if not nome or not preco_texto:
        messagebox.showerror(
            "Erro",
            "Todos os campos devem ser preenchidos!"
        )
        return

    # Tratamento de exceção
    try:
        preco = float(preco_texto)

        if preco < 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Erro",
            "Digite um preço válido!"
        )
        return

    produtos.append({
        "nome": nome,
        "preco": preco
    })

    atualizar_lista()

    entry_nome.delete(0, "end")
    entry_preco.delete(0, "end")

    messagebox.showinfo(
        "Sucesso",
        "Produto cadastrado com sucesso!"
    )

def atualizar_lista():
    textbox_produtos.delete("1.0", "end")

    for i, produto in enumerate(produtos, start=1):
        textbox_produtos.insert(
            "end",
            f"{i}. {produto['nome']} - R$ {produto['preco']:.2f}\n"
        )

# Configuração da janela
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.title("Cadastro de Produtos")
janela.geometry("500x450")

# Título
titulo = ctk.CTkLabel(
    janela,
    text="Cadastro de Produtos",
    font=("Arial", 20)
)
titulo.pack(pady=10)

# Nome
label_nome = ctk.CTkLabel(janela, text="Nome do Produto:")
label_nome.pack()

entry_nome = ctk.CTkEntry(janela, width=250)
entry_nome.pack(pady=5)

# Preço
label_preco = ctk.CTkLabel(janela, text="Preço:")
label_preco.pack()

entry_preco = ctk.CTkEntry(janela, width=250)
entry_preco.pack(pady=5)

# Botão
btn_cadastrar = ctk.CTkButton(
    janela,
    text="Cadastrar",
    command=cadastrar
)
btn_cadastrar.pack(pady=10)

# Lista de produtos
label_lista = ctk.CTkLabel(
    janela,
    text="Produtos Cadastrados:"
)
label_lista.pack()

textbox_produtos = ctk.CTkTextbox(
    janela,
    width=400,
    height=180
)
textbox_produtos.pack(pady=10)

janela.mainloop()