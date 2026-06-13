import customtkinter as ctk
from tkinter import messagebox
import sqlite3

# =========================
# BANCO DE DADOS
# =========================

conexao = sqlite3.connect("biblioteca.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS livros(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    autor TEXT NOT NULL,
    genero TEXT NOT NULL,
    paginas INTEGER NOT NULL,
    resumo TEXT
)
""")

conexao.commit()

# =========================
# FUNÇÕES
# =========================

def abrir_cadastro():

    janela = ctk.CTkToplevel()
    janela.title("Cadastrar Livro")
    janela.geometry("500x500")

    ctk.CTkLabel(janela, text="Título").pack(pady=5)
    titulo = ctk.CTkEntry(janela, width=350)
    titulo.pack()

    ctk.CTkLabel(janela, text="Autor").pack(pady=5)
    autor = ctk.CTkEntry(janela, width=350)
    autor.pack()

    ctk.CTkLabel(janela, text="Gênero").pack(pady=5)
    genero = ctk.CTkEntry(janela, width=350)
    genero.pack()

    ctk.CTkLabel(janela, text="Número de páginas").pack(pady=5)
    paginas = ctk.CTkEntry(janela, width=350)
    paginas.pack()

    ctk.CTkLabel(janela, text="Resumo").pack(pady=5)

    resumo = ctk.CTkTextbox(
        janela,
        width=350,
        height=120
    )
    resumo.pack()

    def salvar():

        try:

            cursor.execute("""
            INSERT INTO livros
            (titulo,autor,genero,paginas,resumo)
            VALUES (?,?,?,?,?)
            """, (
                titulo.get(),
                autor.get(),
                genero.get(),
                int(paginas.get()),
                resumo.get("1.0", "end").strip()
            ))

            conexao.commit()

            messagebox.showinfo(
                "Sucesso",
                "Livro cadastrado!"
            )

            janela.destroy()

        except ValueError:
            messagebox.showerror(
                "Erro",
                "Número de páginas inválido."
            )

    ctk.CTkButton(
        janela,
        text="Salvar",
        command=salvar
    ).pack(pady=20)


def excluir_livro(id_livro, janela_lista):

    cursor.execute(
        "DELETE FROM livros WHERE id=?",
        (id_livro,)
    )

    conexao.commit()

    messagebox.showinfo(
        "Sucesso",
        "Livro excluído."
    )

    janela_lista.destroy()
    listar_livros()


def alterar_livro(id_livro):

    cursor.execute(
        "SELECT * FROM livros WHERE id=?",
        (id_livro,)
    )

    livro = cursor.fetchone()

    janela = ctk.CTkToplevel()
    janela.title("Alterar Livro")
    janela.geometry("500x500")

    ctk.CTkLabel(janela, text="Título").pack(pady=5)
    titulo = ctk.CTkEntry(janela, width=350)
    titulo.pack()
    titulo.insert(0, livro[1])

    ctk.CTkLabel(janela, text="Autor").pack(pady=5)
    autor = ctk.CTkEntry(janela, width=350)
    autor.pack()
    autor.insert(0, livro[2])

    ctk.CTkLabel(janela, text="Gênero").pack(pady=5)
    genero = ctk.CTkEntry(janela, width=350)
    genero.pack()
    genero.insert(0, livro[3])

    ctk.CTkLabel(janela, text="Páginas").pack(pady=5)
    paginas = ctk.CTkEntry(janela, width=350)
    paginas.pack()
    paginas.insert(0, livro[4])

    ctk.CTkLabel(janela, text="Resumo").pack(pady=5)

    resumo = ctk.CTkTextbox(
        janela,
        width=350,
        height=120
    )
    resumo.pack()

    resumo.insert("1.0", livro[5])

    def salvar():

        try:

            cursor.execute("""
            UPDATE livros
            SET titulo=?,
                autor=?,
                genero=?,
                paginas=?,
                resumo=?
            WHERE id=?
            """, (
                titulo.get(),
                autor.get(),
                genero.get(),
                int(paginas.get()),
                resumo.get("1.0", "end").strip(),
                id_livro
            ))

            conexao.commit()

            messagebox.showinfo(
                "Sucesso",
                "Livro alterado!"
            )

            janela.destroy()

        except ValueError:
            messagebox.showerror(
                "Erro",
                "Número de páginas inválido."
            )

    ctk.CTkButton(
        janela,
        text="Salvar Alterações",
        command=salvar
    ).pack(pady=20)


def listar_livros():

    janela_lista = ctk.CTkToplevel()
    janela_lista.title("Livros")
    janela_lista.geometry("800x600")

    cursor.execute("SELECT * FROM livros")
    livros = cursor.fetchall()

    for livro in livros:

        frame = ctk.CTkFrame(janela_lista)
        frame.pack(
            fill="x",
            padx=10,
            pady=5
        )

        texto = (
            f"ID: {livro[0]} | "
            f"Título: {livro[1]} | "
            f"Autor: {livro[2]}"
        )

        ctk.CTkLabel(
            frame,
            text=texto
        ).pack(
            side="left",
            padx=10
        )

        ctk.CTkButton(
            frame,
            text="Alterar",
            width=80,
            command=lambda id=livro[0]:
            alterar_livro(id)
        ).pack(
            side="right",
            padx=5
        )

        ctk.CTkButton(
            frame,
            text="Excluir",
            width=80,
            command=lambda id=livro[0]:
            excluir_livro(id, janela_lista)
        ).pack(
            side="right",
            padx=5
        )

# =========================
# JANELA PRINCIPAL
# =========================

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("Biblioteca")
app.geometry("300x200")

ctk.CTkButton(
    app,
    text="Cadastrar Livro",
    command=abrir_cadastro,
    width=200
).pack(pady=20)

ctk.CTkButton(
    app,
    text="Listar Livros",
    command=listar_livros,
    width=200
).pack(pady=10)

app.mainloop()

conexao.close()