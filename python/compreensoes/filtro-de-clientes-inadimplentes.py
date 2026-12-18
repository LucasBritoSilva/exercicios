# Filtro de inadimplentes com list comprehension
# ---------------------------------------------------------------------------
# Objetivo : criar a lista (cpf, valor devido) dos clientes que devem há mais
#            de 20 dias, sem valor mínimo, como define este enunciado.
# Entrada  : nenhuma; os clientes são lidos de
#            python/dados/clientes-devedores.csv.
# Saída    : a quantidade de inadimplentes e o CPF com o valor de cada um.
# Exemplo  : Saída (resumo):
#            78 clientes inadimplentes
#            ('462.286.561-65', 14405)

import csv
from pathlib import Path

arquivo = Path(__file__).parent.parent / "dados" / "clientes-devedores.csv"

with arquivo.open(encoding="utf-8", newline="") as dados:
    clientes = [
        (linha["cpf"], int(linha["valor"]), int(linha["dias"]))
        for linha in csv.DictReader(dados)
    ]

inadimplentes = [(cpf, valor) for cpf, valor, dias in clientes if dias > 20]

print(f"{len(inadimplentes)} clientes inadimplentes")

for cliente in inadimplentes:
    print(cliente)
