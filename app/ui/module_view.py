"""Tela de um modulo: teoria + editor de exercicio + compilar/rodar + acesso ao simulador."""
import os
import tkinter as tk
from tkinter import ttk

from core.compiler import compilar_e_rodar
from core.progress_store import marcar_concluido
from core.modules import MODULOS

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
CONTENT_DIR = os.path.join(PROJECT_ROOT, "content")
WORKSPACE_DIR = os.path.join(PROJECT_ROOT, "workspace")


class ModuleView(tk.Frame):
    def __init__(self, master, app, modulo_id):
        super().__init__(master)
        self.app = app
        self.modulo_id = modulo_id
        self.pasta_modulo = os.path.join(CONTENT_DIR, modulo_id)
        self._montar()

    def _titulo_modulo(self):
        for m in MODULOS:
            if m["id"] == self.modulo_id:
                return m["titulo"]
        return self.modulo_id

    def _montar(self):
        topo = tk.Frame(self)
        topo.pack(fill="x", padx=15, pady=10)

        voltar = ttk.Button(topo, text="< Voltar", command=self.app.abrir_home)
        voltar.pack(side="left")

        titulo = tk.Label(topo, text=self._titulo_modulo(), font=("Segoe UI", 14, "bold"))
        titulo.pack(side="left", padx=15)

        corpo = tk.PanedWindow(self, orient="horizontal", sashwidth=6)
        corpo.pack(fill="both", expand=True, padx=15, pady=(0, 10))

        # Coluna esquerda: teoria
        painel_teoria = tk.Frame(corpo)
        tk.Label(painel_teoria, text="Teoria", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        texto_teoria = tk.Text(painel_teoria, wrap="word", height=25, width=45)
        texto_teoria.pack(fill="both", expand=True)
        texto_teoria.insert("1.0", self._ler_arquivo("teoria.md"))
        texto_teoria.config(state="disabled")
        corpo.add(painel_teoria)

        # Coluna direita: exercicio + saida
        painel_exercicio = tk.Frame(corpo)
        tk.Label(painel_exercicio, text="Escreva seu codigo aqui (exercicio.c)", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.editor = tk.Text(painel_exercicio, wrap="none", height=15, width=55, font=("Consolas", 10))
        self.editor.pack(fill="both", expand=True)
        self.editor.insert("1.0", self._ler_arquivo("exercicio.c"))

        botoes = tk.Frame(painel_exercicio)
        botoes.pack(fill="x", pady=6)
        ttk.Button(botoes, text="Compilar e Rodar", command=self._compilar_e_rodar).pack(side="left")
        ttk.Button(botoes, text="Ver Simulacao Passo a Passo", command=self._abrir_simulador).pack(side="left", padx=8)
        ttk.Button(botoes, text="Marcar Modulo como Concluido", command=self._marcar_concluido).pack(side="left")

        tk.Label(painel_exercicio, text="Saida", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(10, 0))
        self.saida = tk.Text(painel_exercicio, wrap="word", height=8, width=55, bg="#111", fg="#0f0", font=("Consolas", 10))
        self.saida.pack(fill="both", expand=True)

        corpo.add(painel_exercicio)

    def _ler_arquivo(self, nome):
        caminho = os.path.join(self.pasta_modulo, nome)
        if not os.path.exists(caminho):
            return ""
        with open(caminho, "r", encoding="utf-8") as f:
            return f.read()

    def _compilar_e_rodar(self):
        os.makedirs(WORKSPACE_DIR, exist_ok=True)
        caminho_c = os.path.join(WORKSPACE_DIR, self.modulo_id + ".c")
        with open(caminho_c, "w", encoding="utf-8") as f:
            f.write(self.editor.get("1.0", "end-1c"))

        resultado = compilar_e_rodar(caminho_c)

        self.saida.delete("1.0", "end")
        if not resultado["ok"]:
            self.saida.insert("1.0", "ERRO DE COMPILACAO:\n" + resultado["erro"])
        else:
            texto = resultado["saida"]
            if resultado["erro"]:
                texto += "\n\n[erros/avisos em tempo de execucao]\n" + resultado["erro"]
            self.saida.insert("1.0", texto or "(programa nao imprimiu nada)")

    def _abrir_simulador(self):
        self.app.abrir_simulador(self.modulo_id)

    def _marcar_concluido(self):
        marcar_concluido(self.modulo_id)
        self.app.abrir_home()
