"""Le e grava o progresso do usuario (modulos concluidos) em progress.json."""
import json
import os

PROGRESS_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "progress.json")


def load_progress():
    if not os.path.exists(PROGRESS_PATH):
        return {"concluidos": []}
    with open(PROGRESS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_progress(progress):
    with open(PROGRESS_PATH, "w", encoding="utf-8") as f:
        json.dump(progress, f, ensure_ascii=False, indent=2)


def marcar_concluido(modulo_id):
    progress = load_progress()
    if modulo_id not in progress["concluidos"]:
        progress["concluidos"].append(modulo_id)
        save_progress(progress)


def esta_concluido(modulo_id):
    return modulo_id in load_progress()["concluidos"]
