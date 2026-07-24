"""Tela de simulacao passo a passo: mostra o codigo com a linha atual destacada
e o estado das variaveis apos cada passo, usando um trace.json pre-escrito."""
import os
import tkinter as tk
from tkinter import ttk

from core.trace_player import TracePlayer

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
CONTENT_DIR = os.path.join(PROJECT_ROOT, "content")


class SimulatorView(tk.Frame):
    def __init__(self, master, app, modulo_id):
        super().__init__(master)
        self.app = app
        self.modulo_id = modulo_id
        pasta_modulo = os.path.join(CONTENT_DIR, modulo_id)
        self.codigo_linhas = self._ler_codigo(os.path.join(pasta_modulo, "exemplo.c"))
        self.player = TracePlayer(os.path.join(pasta_modulo, "trace.json"))
        self._montar()
        self._atualizar()

    def _ler_codigo(self, caminho):
        with open(caminho, "r", encoding="utf-8") as f:
            return f.readlines()

    def _montar(self):
        topo = tk.Frame(self)
        topo.pack(fill="x", padx=15, pady=10)
        ttk.Button(topo, text="< Voltar ao Modulo", command=lambda: self.app.abrir_modulo(self.modulo_id)).pack(side="left")
        tk.Label(topo, text="Simulacao Passo a Passo", font=("Segoe UI", 14, "bold")).pack(side="left", padx=15)

        corpo = tk.Frame(self)
        corpo.pack(fill="both", expand=True, padx=15, pady=(0, 10))

        # Codigo com linha destacada
        self.codigo_texto = tk.Text(corpo, wrap="none", width=55, height=25, font=("Consolas", 10))
        self.codigo_texto.pack(side="left", fill="both", expand=True)
        self.codigo_texto.insert("1.0", "".join(self.codigo_linhas))
        self.codigo_texto.tag_config("linha_atual", background="#ffe066")
        self.codigo_texto.config(state="disabled")

        # Painel lateral: descricao + variaveis
        painel = tk.Frame(corpo)
        painel.pack(side="left", fill="both", expand=True, padx=(15, 0))

        tk.Label(painel, text="O que aconteceu", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.descricao_label = tk.Label(painel, text="", wraplength=300, justify="left")
        self.descricao_label.pack(anchor="w", pady=(0, 15))

        tk.Label(painel, text="Variaveis", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.variaveis_texto = tk.Text(painel, height=12, width=35, font=("Consolas", 10))
        self.variaveis_texto.pack(anchor="w")

        self.passo_label = tk.Label(painel, text="")
        self.passo_label.pack(anchor="w", pady=(15, 5))

        nav = tk.Frame(painel)
        nav.pack(anchor="w")
        ttk.Button(nav, text="<< Reiniciar", command=self._reiniciar).pack(side="left")
        ttk.Button(nav, text="< Anterior", command=self._anterior).pack(side="left", padx=5)
        ttk.Button(nav, text="Proximo >", command=self._proximo).pack(side="left")

    def _atualizar(self):
        passo = self.player.passo_atual

        self.codigo_texto.config(state="normal")
        self.codigo_texto.tag_remove("linha_atual", "1.0", "end")
        linha = passo["linha"]
        self.codigo_texto.tag_add("linha_atual", f"{linha}.0", f"{linha}.end")
        self.codigo_texto.see(f"{linha}.0")
        self.codigo_texto.config(state="disabled")

        self.descricao_label.config(text=passo["descricao"])

        self.variaveis_texto.delete("1.0", "end")
        for nome, valor in passo["variaveis"].items():
            self.variaveis_texto.insert("end", f"{nome} = {valor}\n")

        self.passo_label.config(text=f"Passo {self.player.indice + 1} de {self.player.total}")

    def _proximo(self):
        self.player.avancar()
        self._atualizar()

    def _anterior(self):
        self.player.voltar()
        self._atualizar()

    def _reiniciar(self):
        self.player.reiniciar()
        self._atualizar()
