import tkinter as tk

class DashboardPage(tk.Frame):

    def __init__(self, master):
        super().__init__(master)

        titulo = tk.Label(
            self,
            text="Dashboard",
            font=("Arial",22,"bold")
        )

        titulo.pack(pady=20)

        texto = tk.Label(
            self,
            text="Bem-vindo à Next Target OS"
        )

        texto.pack()
