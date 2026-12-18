# Percentual de stockout
# ---------------------------------------------------------------------------
# Objetivo : calcular o stockout: valor perdido por falta de estoque dividido
#            pela soma do valor concluído com o perdido. Cancelamentos por
#            outros motivos não contam. A função calcular_stockout recebe o
#            dicionário {código: (valor, status, motivo)} e retorna a fração
#            perdida.
# Entrada  : nenhuma; as 200 vendas são lidas de
#            python/dados/vendas-stockout.csv.
# Saída    : o percentual de stockout com 2 casas decimais.
# Exemplo  : Saída:
#            Stockout: 7.65%

import csv
from pathlib import Path


def calcular_stockout(vendas):
    concluidas = 0
    perdidas = 0

    for valor, status, motivo in vendas.values():
        if status == "Concluído":
            concluidas += valor
        elif motivo == "Estoque em Falta":
            perdidas += valor

    return perdidas / (concluidas + perdidas)


arquivo = Path(__file__).parent.parent / "dados" / "vendas-stockout.csv"
vendas = {}

with arquivo.open(encoding="utf-8", newline="") as dados:
    for linha in csv.DictReader(dados):
        vendas[linha["codigo"]] = (
            int(linha["valor"]),
            linha["status"],
            linha["motivo"],
        )

print(f"Stockout: {calcular_stockout(vendas):.2%}")
