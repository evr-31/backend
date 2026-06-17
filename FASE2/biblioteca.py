import customtkinter as ctk
import sqlite3
from tkinter import messagebox
from datetime import datetime, timedelta

# Configurações visuais do CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class BancoDeDados:
    def __init__(self):
        self.conn = sqlite3.connect('biblioteca.db')
        self.c = self.conn.cursor()
        self.criar_tabelas()

    def criar_tabelas(self):

      #  self.c.execute('DROP TABLE IF EXISTS livros') força a criação de uma nova tabela, depois apagamos do codigo para ele nao apagar os livros #

        self.c.execute('''CREATE TABLE IF NOT EXISTS livros (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            titulo TEXT, autor TEXT, genero TEXT, 
                            paginas INTEGER, quantidade INTEGER)''')
        
        self.c.execute('''CREATE TABLE IF NOT EXISTS usuarios (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            nome TEXT, cpf TEXT, telefone TEXT, email TEXT)''')
        
        self.c.execute('''CREATE TABLE IF NOT EXISTS emprestimos (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            usuario TEXT, livro TEXT, 
                            data_emprestimo TEXT, data_devolucao TEXT, status TEXT)''')
        self.conn.commit()

class SistemaBiblioteca(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.db = BancoDeDados()
        
        self.title("SISTEMA DE BIBLIOTECA")
        self.geometry("400x500")
        self.eval('tk::PlaceWindow . center')
        
        self.titulo_label = ctk.CTkLabel(self, text="SISTEMA DE BIBLIOTECA", font=("Arial", 20, "bold"))
        self.titulo_label.pack(pady=40)

        # Botões do Menu Principal
        botoes = [
            ("Cadastro de Livros", self.abrir_cadastro_livros),
            ("Cadastro de Usuários", self.abrir_cadastro_usuarios),
            ("Empréstimos", self.abrir_emprestimos),
            ("Consultar Empréstimos", self.abrir_consulta_emprestimos)
        ]

        for texto, comando in botoes:
            btn = ctk.CTkButton(self, text=texto, command=comando, width=250, height=40)
            btn.pack(pady=15)

    def abrir_cadastro_livros(self):
        janela = ctk.CTkToplevel(self)
        janela.title("Cadastro de Livros")
        janela.geometry("400x550")
        janela.grab_set() # Foca nesta janela

        campos = ["Título", "Autor", "Gênero", "Páginas", "Quantidade"]
        entries = {}

        for campo in campos:
            ctk.CTkLabel(janela, text=campo).pack(pady=(10, 0))
            entry = ctk.CTkEntry(janela, width=300)
            entry.pack(pady=(0, 10))
            entries[campo] = entry

        def salvar():
            try:
                self.db.c.execute("INSERT INTO livros (titulo, autor, genero, paginas, quantidade) VALUES (?, ?, ?, ?, ?)",
                                  (entries["Título"].get(), entries["Autor"].get(), entries["Gênero"].get(), 
                                   int(entries["Páginas"].get()), int(entries["Quantidade"].get())))
                self.db.conn.commit()
                messagebox.showinfo("Sucesso", "Livro cadastrado com sucesso!")
                janela.destroy()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao salvar: {e}")

        ctk.CTkButton(janela, text="Salvar", command=salvar).pack(pady=20)

    def abrir_cadastro_usuarios(self):
        janela = ctk.CTkToplevel(self)
        janela.title("Cadastro de Usuários")
        janela.geometry("400x450")
        janela.grab_set()

        campos = ["Nome", "CPF", "Telefone", "Email"]
        entries = {}

        for campo in campos:
            ctk.CTkLabel(janela, text=campo).pack(pady=(10, 0))
            entry = ctk.CTkEntry(janela, width=300)
            entry.pack(pady=(0, 10))
            entries[campo] = entry

        def salvar():
            try:
                self.db.c.execute("INSERT INTO usuarios (nome, cpf, telefone, email) VALUES (?, ?, ?, ?)",
                                  (entries["Nome"].get(), entries["CPF"].get(), 
                                   entries["Telefone"].get(), entries["Email"].get()))
                self.db.conn.commit()
                messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso!")
                janela.destroy()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao salvar: {e}")

        ctk.CTkButton(janela, text="Salvar", command=salvar).pack(pady=20)

    def abrir_emprestimos(self):
        # Janela simples para registrar um empréstimo (não mostrada nas imagens, mas necessária)
        janela = ctk.CTkToplevel(self)
        janela.title("Realizar Empréstimo")
        janela.geometry("400x350")
        janela.grab_set()

        ctk.CTkLabel(janela, text="CPF do Usuário").pack(pady=(10, 0))
        entry_cpf = ctk.CTkEntry(janela, width=300)
        entry_cpf.pack(pady=(0, 10))

        ctk.CTkLabel(janela, text="Título do Livro").pack(pady=(10, 0))
        entry_livro = ctk.CTkEntry(janela, width=300)
        entry_livro.pack(pady=(0, 10))

        def registrar_emprestimo():
            cpf = entry_cpf.get()
            titulo = entry_livro.get()
            data_emp = datetime.now().strftime("%d/%m/%Y")
            data_dev = (datetime.now() + timedelta(days=7)).strftime("%d/%m/%Y") # Empréstimo de 7 dias

            # Buscar nome do usuário
            self.db.c.execute("SELECT nome FROM usuarios WHERE cpf=?", (cpf,))
            user = self.db.c.fetchone()
            
            if user:
                nome_usuario = user[0]
                self.db.c.execute("INSERT INTO emprestimos (usuario, livro, data_emprestimo, data_devolucao, status) VALUES (?, ?, ?, ?, ?)",
                                  (nome_usuario, titulo, data_emp, data_dev, "Emprestado"))
                self.db.conn.commit()
                messagebox.showinfo("Sucesso", "Empréstimo registrado!")
                janela.destroy()
            else:
                messagebox.showwarning("Aviso", "Usuário não encontrado.")

        ctk.CTkButton(janela, text="Registrar", command=registrar_emprestimo).pack(pady=20)

    def abrir_consulta_emprestimos(self):
        janela = ctk.CTkToplevel(self)
        janela.title("Livros Emprestados")
        janela.geometry("600x400")
        janela.grab_set()

        textbox = ctk.CTkTextbox(janela, width=560, height=360)
        textbox.pack(padx=20, pady=20)

        # Buscar dados do banco
        self.db.c.execute("SELECT usuario, livro, data_emprestimo, data_devolucao, status FROM emprestimos")
        registros = self.db.c.fetchall()

        if not registros:
            textbox.insert("0.0", "Nenhum empréstimo registrado no momento.")
        else:
            for reg in registros:
                texto = (f"Usuário: {reg[0]}"
                         f"Livro: {reg[1]}"
                         f"Empréstimo: {reg[2]}"
                         f"Devolução: {reg[3]}"
                         f"Status: {reg[4]}"
                         f"{'-'*40}")
                textbox.insert("end", texto)
        
        textbox.configure(state="disabled") # Torna o campo apenas leitura

if __name__ == "__main__":
    app = SistemaBiblioteca()
    app.mainloop()