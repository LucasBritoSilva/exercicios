# Cadastro de contatos em TXT
# ---------------------------------------------------------------------------
# Objetivo: cadastrar e consultar contatos armazenados em um arquivo de texto.
# Entrada : nome e telefone dos contatos.
# Saída   : arquivo de contatos e listagem dos registros.
# Exemplo : Ana - 99999-1234.

from pathlib import Path

caminho = Path(__file__).parent / "contatos.txt"

while True:
    nome = input("Nome (ou sair): ").strip()

    if nome.lower() == "sair":
        break

    telefone = input("Telefone: ")

    with open(caminho, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{nome} - {telefone}\n")

    print("Contato cadastrado.\n")

# Exibe todos os contatos armazenados.
if caminho.exists():
    with open(caminho, "r", encoding="utf-8") as arquivo:
        contatos = arquivo.readlines()

    print("\nContatos cadastrados:")

    for contato in contatos:
        print(contato.strip())
else:
    print("Nenhum contato cadastrado.")
