import tkinter as tk


class Header(tk.Frame):

    def __init__(self, master):

        super().__init__(master, bg="#0F172A", height=60)

        self.pack_propagate(False)

        titulo = tk.Label(
            self,
            text="NEXT TARGET CONTROL CENTER",
            bg="#0F172A",
            fg="white",
            font=("Arial",16,"bold")
        )

        titulo.pack(side="left", padx=20)

        status = tk.Label(
            self,
            text="🟢 ONLINE",
            bg="#0F172A",
            fg="#22C55E",
            font=("Arial",12,"bold")
        )

        status.pack(side="right", padx=20)
