import tkinter as tk


class Sidebar(tk.Frame):

    def __init__(self, master):

        super().__init__(
            master,
            bg="#1F2937",
            width=180
        )

        self.pack_propagate(False)

        botoes = [
            "🏠 Dashboard",
            "🌐 Rede",
            "🐳 Docker",
            "🗄 Banco",
            "💾 Backup",
            "⚙ Config"
        ]

        for texto in botoes:

            tk.Button(
                self,
                text=texto,
                relief="flat"
            ).pack(fill="x", padx=10, pady=5)
