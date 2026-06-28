import tkinter as tk

from gui.sidebar import Sidebar
from gui.dashboard import Dashboard


def iniciar():

    janela = tk.Tk()

    janela.title("Next Target OS v0.1")

    janela.geometry("1000x600")

    Sidebar(janela).pack(side="left", fill="y")

    Dashboard(janela).pack(side="right", fill="both", expand=True)

    janela.mainloop()
