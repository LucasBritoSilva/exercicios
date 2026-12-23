# Cadastro persistente de livros em JSON
# ---------------------------------------------------------------------------
# Objetivo: cadastrar livros preservando os registros anteriores.
# Entrada : título, autor e ano de publicação.
# Saída   : arquivo JSON atualizado e listagem dos livros.
# Exemplo : 1984 - George Orwell - 1949.

import json
from pathlib import Path

caminho = Path(__file__).parent / "livros.json"


def cadastrar_livro(livros):
    titulo = input("Título: ")
    autor = input("Autor: ")
    ano = int(input("Ano de publicação: "))

    livro = {
        "titulo": titulo,
        "autor": autor,
        "ano": ano
    }

    livros.append(livro)


def listar_livros(livros):
    print("\n===== LIVROS CADASTRADOS =====")

    for livro in livros:
        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Ano: {livro['ano']}\n")


try:
    with open(caminho, "r", encoding="utf-8") as arquivo:
        livros = json.load(arquivo)

except FileNotFoundError:
    livros = []

except json.JSONDecodeError:
    print("O arquivo JSON está inválido.")
    livros = None

if livros is not None:
    try:
        cadastrar_livro(livros)

    except ValueError:
        print("O ano deve ser um número inteiro.")

    else:
        with open(caminho, "w", encoding="utf-8") as arquivo:
            json.dump(livros, arquivo, indent=4, ensure_ascii=False)

        print("Livro cadastrado com sucesso.")
        listar_livros(livros)
