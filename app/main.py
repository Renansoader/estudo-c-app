"""Ponto de entrada do app. Roda com: python app/main.py"""
import os
import sys
import tkinter as tk

sys.path.insert(0, os.path.dirname(__file__))

from ui.home_view import HomeView
from ui.module_view import ModuleView
from ui.simulator_view import SimulatorView


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Estudo de C do Zero")
        self.geometry("1100x700")

        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.frame_atual = None
        self.abrir_home()

    def _trocar_frame(self, novo_frame):
        if self.frame_atual is not None:
            self.frame_atual.destroy()
        self.frame_atual = novo_frame
        self.frame_atual.pack(fill="both", expand=True)

    def abrir_home(self):
        self._trocar_frame(HomeView(self.container, self))

    def abrir_modulo(self, modulo_id):
        self._trocar_frame(ModuleView(self.container, self, modulo_id))

    def abrir_simulador(self, modulo_id):
        self._trocar_frame(SimulatorView(self.container, self, modulo_id))


if __name__ == "__main__":
    app = App()
    app.mainloop()
