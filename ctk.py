import customtkinter as ctk

janela = ctk.CTk()
janela.geometry("400x200")

texto = ctk.CTkLabel(
    janela,
    text = "Olá mundo!!",
    font = ("Arial", 24)
)

texto.pack(pady=20)
janela.mainloop()