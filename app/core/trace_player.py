"""Carrega trace.json (passos pre-escritos) e controla navegacao passo a passo.

Formato do trace.json: lista de passos, cada um:
{
  "linha": 5,               numero da linha do exercicio.c executada nesse passo
  "descricao": "texto",     explicacao em portugues do que aconteceu
  "variaveis": {"x": 3}     estado das variaveis apos executar a linha
}
"""
import json


class TracePlayer:
    def __init__(self, caminho_trace_json):
        with open(caminho_trace_json, "r", encoding="utf-8") as f:
            self.passos = json.load(f)
        self.indice = 0

    @property
    def total(self):
        return len(self.passos)

    @property
    def passo_atual(self):
        return self.passos[self.indice]

    def tem_proximo(self):
        return self.indice < self.total - 1

    def tem_anterior(self):
        return self.indice > 0

    def avancar(self):
        if self.tem_proximo():
            self.indice += 1
        return self.passo_atual

    def voltar(self):
        if self.tem_anterior():
            self.indice -= 1
        return self.passo_atual

    def reiniciar(self):
        self.indice = 0
        return self.passo_atual
