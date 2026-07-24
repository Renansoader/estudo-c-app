"""Tela inicial: lista os modulos da trilha com marca de concluido."""
import tkinter as tk
from tkinter import ttk

from core.modules import MODULOS
from core.progress_store import esta_concluido


class HomeView(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master)
        self.app = app
        self._montar()

    def _montar(self):
        titulo = tk.Label(self, text="Estudo de C do Zero", font=("Segoe UI", 18, "bold"))
        titulo.pack(pady=(20, 10))

        subtitulo = tk.Label(self, text="Escolha um modulo para comecar", font=("Segoe UI", 11))
        subtitulo.pack(pady=(0, 20))

        lista_frame = tk.Frame(self)
        lista_frame.pack(fill="both", expand=True, padx=40)

        for modulo in MODULOS:
            concluido = esta_concluido(modulo["id"])
            marca = "[OK]" if concluido else "[  ]"
            texto = f"{marca}  {modulo['titulo']}"

            botao = ttk.Button(
                lista_frame,
                text=texto,
                command=lambda m=modulo["id"]: self.app.abrir_modulo(m),
            )
            botao.pack(fill="x", pady=4)
