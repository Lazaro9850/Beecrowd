"""Confere as soluções com os casos de testes/casos.json.

Uso:
    python testar.py              testa Python e, se houver JDK, Java
    python testar.py python       testa só Python
    python testar.py java 1036    testa só o problema 1036 em Java
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).parent
CASOS = json.loads((RAIZ / "testes" / "casos.json").read_text(encoding="utf-8"))


def numero(arquivo):
    return re.search(r"\d{4}", arquivo.name).group()


def normalizar(texto):
    return [linha.rstrip() for linha in texto.strip().splitlines()]


def testar(arquivo, comando):
    """Devolve a lista de erros encontrados na solução."""
    casos = CASOS.get(numero(arquivo))
    if not casos:
        return [f"{arquivo.name}: sem caso de teste"]

    erros = []
    for caso in casos:
        try:
            saida = subprocess.run(
                comando, input=caso["entrada"] + "\n", capture_output=True, text=True, timeout=20
            )
        except subprocess.TimeoutExpired:
            erros.append(f"{arquivo.name}: demorou demais com {caso['entrada']!r}")
            continue
        if saida.returncode != 0 or normalizar(saida.stdout) != normalizar(caso["saida"]):
            erros.append(
                f"{arquivo.name}: entrada {caso['entrada']!r}\n"
                f"  esperado: {caso['saida']!r}\n"
                f"  obtido:   {saida.stdout!r}\n{saida.stderr}"
            )
    return erros


def testar_linguagem(linguagem, filtro, pasta_classes):
    if linguagem == "python":
        arquivos = sorted((RAIZ / "python").glob("*.py"))
        comando = lambda arq: [sys.executable, str(arq)]
    else:
        arquivos = sorted((RAIZ / "java").glob("*.java"))
        subprocess.run(
            ["javac", "-encoding", "UTF-8", "-d", pasta_classes, *map(str, arquivos)], check=True
        )
        comando = lambda arq: ["java", "-cp", pasta_classes, arq.stem]

    arquivos = [arq for arq in arquivos if not filtro or numero(arq) == filtro]
    with ThreadPoolExecutor(4) as executor:
        resultados = list(executor.map(lambda arq: testar(arq, comando(arq)), arquivos))

    corretos = sum(not erros for erros in resultados)
    print(f"{linguagem}: {corretos} de {len(arquivos)} soluções corretas")
    for erros in resultados:
        for erro in erros:
            print(erro)
    return bool(arquivos) and corretos == len(arquivos)


def main():
    parser = argparse.ArgumentParser(description="Testa as soluções do Beecrowd.")
    parser.add_argument("linguagem", nargs="?", choices=["python", "java"])
    parser.add_argument("problema", nargs="?", help="número do problema, ex.: 1036")
    args = parser.parse_args()

    linguagens = [args.linguagem] if args.linguagem else ["python", "java"]
    if not args.linguagem and not shutil.which("javac"):
        print("java: ignorado (JDK não encontrado)")
        linguagens.remove("java")

    with tempfile.TemporaryDirectory() as pasta:
        ok = [testar_linguagem(lingua, args.problema, pasta) for lingua in linguagens]
    sys.exit(0 if all(ok) else 1)


if __name__ == "__main__":
    main()
