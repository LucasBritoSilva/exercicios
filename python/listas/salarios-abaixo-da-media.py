# Salários abaixo da média
# ---------------------------------------------------------------------------
# Objetivo : contar os funcionários com mais de 25 anos que recebem menos do
#            que a média de todos os salários. Os dados de 30 funcionários
#            estão em listas paralelas.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a quantidade de funcionários nessa situação.
# Exemplo  : Saída:
#            12 funcionários com mais de 25 anos ganham menos que a média

idades = [
    35, 32, 50, 33, 48, 50, 33, 48, 22, 49, 35, 38, 20, 47, 49, 48, 34, 21, 48,
    44, 48, 30, 25, 42, 42, 23, 25, 23, 38, 35,
]
salarios = [
    3739, 2219, 3554, 3978, 4014, 3270, 4792, 3879, 2981, 2384, 4826, 2460,
    3680, 4318, 1872, 1770, 4640, 3929, 3295, 1729, 3965, 4267, 4007, 1916,
    2987, 2943, 3852, 4543, 2055, 1730,
]

media = sum(salarios) / len(salarios)
quantidade = 0

for posicao in range(len(idades)):
    if idades[posicao] > 25 and salarios[posicao] < media:
        quantidade += 1

print(f"{quantidade} funcionários com mais de 25 anos ganham menos que a média")
