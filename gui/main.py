import tkinter as tk

from gui.sidebar import Sidebar
from gui.dashboard import Dashboard

janela = tk.Tk()

janela.title("Next Target Control Center")

janela.geometry("1000x600")

janela.configure(bg="#2B2B2B")

# -------- Sidebar --------

sidebar = Sidebar(janela)
sidebar.pack(side="left", fill="y")

# -------- Dashboard --------

dashboard = Dashboard(janela)
dashboard.pack(side="right", fill="both", expand=True)

janela.mainloop()
