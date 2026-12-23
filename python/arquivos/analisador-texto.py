# Analisador de texto
# ---------------------------------------------------------------------------
# Objetivo: analisar o conteúdo de um arquivo de texto.
# Entrada : arquivo texto.txt.
# Saída   : quantidade de linhas, palavras e caracteres.
# Exemplo : "Olá mundo" -> 1 linha, 2 palavras e 9 caracteres.

from pathlib import Path

caminho = Path(__file__).parent / "texto.txt"

try:
    with open(caminho, "r", encoding="utf-8") as arquivo:
        texto = arquivo.read()

except FileNotFoundError:
    print("Arquivo não encontrado.")

else:
    linhas = texto.splitlines()
    palavras = texto.split()
    caracteres = len(texto)

    print("===== ANÁLISE DO TEXTO =====")
    print(f"Linhas: {len(linhas)}")
    print(f"Palavras: {len(palavras)}")
    print(f"Caracteres: {caracteres}")

    if palavras:
        maior_palavra = max(palavras, key=len)
        print(f"Maior palavra: {maior_palavra}")
