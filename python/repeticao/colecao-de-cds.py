# Coleção de CDs
# ---------------------------------------------------------------------------
# Objetivo : calcular o valor total investido em uma coleção de CDs e o valor
#            médio por CD.
# Entrada  : a quantidade de CDs (inteiro) e o valor pago em cada um (real), um
#            por linha.
# Saída    : o total investido e a média com 2 casas decimais.
# Exemplo  : Entrada:
#            3
#            20
#            35.5
#            25
#            Saída:
#            Total investido: R$ 80.50
#            Valor médio por CD: R$ 26.83

quantidade = int(input("Quantidade de CDs: "))
total = 0

for cd in range(1, quantidade + 1):
    total += float(input(f"Valor do CD {cd}: "))

print(f"Total investido: R$ {total:.2f}")

if quantidade > 0:
    print(f"Valor médio por CD: R$ {total / quantidade:.2f}")
