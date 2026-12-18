# Clientes inadimplentes
# ---------------------------------------------------------------------------
# Objetivo : identificar quem deve mais de R$ 1000 há mais de 20 dias. A função
#            listar_inadimplentes recebe uma lista de tuplas (cpf, valor
#            devido, dias) e retorna a lista com os CPFs inadimplentes.
# Entrada  : nenhuma; os clientes são lidos de
#            python/dados/clientes-devedores.csv.
# Saída    : a quantidade de inadimplentes e a lista de CPFs.
# Exemplo  : Saída (resumo):
#            74 clientes inadimplentes
#            462.286.561-65

import csv
from pathlib import Path


def listar_inadimplentes(clientes):
    inadimplentes = []

    for cpf, valor, dias in clientes:
        if valor > 1000 and dias > 20:
            inadimplentes.append(cpf)

    return inadimplentes


arquivo = Path(__file__).parent.parent / "dados" / "clientes-devedores.csv"
clientes = []

with arquivo.open(encoding="utf-8", newline="") as dados:
    for linha in csv.DictReader(dados):
        clientes.append((linha["cpf"], int(linha["valor"]), int(linha["dias"])))

inadimplentes = listar_inadimplentes(clientes)

print(f"{len(inadimplentes)} clientes inadimplentes")

for cpf in inadimplentes:
    print(cpf)
