import tkinter as tk


class PageManager(tk.Frame):

    def __init__(self, master):
        super().__init__(master)

        self.pack(
            side="right",
            fill="both",
            expand=True
        )
