"""Compila e roda um arquivo .c usando gcc via subprocess."""
import subprocess
import os


def compilar_e_rodar(caminho_c, entrada_stdin=""):
    """Compila caminho_c com gcc e roda o binario gerado.

    Retorna dict: {"ok": bool, "saida": str, "erro": str}
    """
    pasta = os.path.dirname(caminho_c)
    nome_base = os.path.splitext(os.path.basename(caminho_c))[0]
    caminho_exe = os.path.join(pasta, nome_base + ".exe")

    compile_result = subprocess.run(
        ["gcc", caminho_c, "-o", caminho_exe],
        capture_output=True, text=True,
    )
    if compile_result.returncode != 0:
        return {"ok": False, "saida": "", "erro": compile_result.stderr}

    try:
        run_result = subprocess.run(
            [caminho_exe],
            input=entrada_stdin,
            capture_output=True, text=True,
            timeout=10,
        )
    except subprocess.TimeoutExpired:
        return {"ok": False, "saida": "", "erro": "Programa demorou demais (timeout de 10s). Verifique loops infinitos."}

    return {"ok": True, "saida": run_result.stdout, "erro": run_result.stderr}
