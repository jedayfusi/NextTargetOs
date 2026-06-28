import tkinter as tk
from tkinter import ttk
from backend import system


class Dashboard(tk.Frame):

    def __init__(self, master):
        super().__init__(master)

        self.pack(fill="both", expand=True)

        self.titulo = tk.Label(
            self,
            text="Dashboard",
            font=("Arial", 18, "bold")
        )
        self.titulo.pack(pady=20)

        self.lblSistema = tk.Label(self)
        self.lblKernel = tk.Label(self)
        self.lblHost = tk.Label(self)
        self.lblIP = tk.Label(self)
        self.lblCPU = tk.Label(self)

        self.lblSistema.pack(anchor="w", padx=20)
        self.lblKernel.pack(anchor="w", padx=20)
        self.lblHost.pack(anchor="w", padx=20)
        self.lblIP.pack(anchor="w", padx=20)
        self.lblCPU.pack(anchor="w", padx=20)

        self.cpuBar = ttk.Progressbar(
            self,
            length=300,
            maximum=100
        )
        self.cpuBar.pack(anchor="w", padx=20, pady=5)

        self.atualizar()

    def atualizar(self):

        self.lblSistema.config(
            text=f"Sistema: {system.sistema()}"
        )

        self.lblKernel.config(
            text=f"Kernel: {system.kernel()}"
        )

        self.lblHost.config(
            text=f"Hostname: {system.hostname()}"
        )

        self.lblIP.config(
            text=f"IP: {system.ip()}"
        )

        cpu = system.cpu()

        self.lblCPU.config(
            text=f"🖥 CPU: {cpu}%"
        )

        self.cpuBar["value"] = cpu

        self.after(1000, self.atualizar)