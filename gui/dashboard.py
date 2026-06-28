import tkinter as tk
from backend import system


class Dashboard(tk.Frame):

    def __init__(self, master):
        super().__init__(master)

        self.pack(fill="both", expand=True)

        self.titulo = tk.Label(
            self,
            text="Dashboard",
            font=("Arial",18,"bold")
        )

        self.titulo.pack(pady=20)

        self.cpu = tk.Label(self)
        self.cpu.pack()

        self.atualizar()

    def atualizar(self):

        self.cpu.config(
            text=f"CPU: {system.cpu()} %"
        )

        self.after(1000,self.atualizar)
