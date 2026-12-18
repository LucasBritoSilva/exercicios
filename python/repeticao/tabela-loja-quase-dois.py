# Tabela de preços da Lojas Quase Dois
# ---------------------------------------------------------------------------
# Objetivo : montar a tabela com o preço de 1 a 50 produtos de R$ 1.99.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o título e uma linha para cada quantidade.
# Exemplo  : Saída (resumo):
#            Lojas Quase Dois - Tabela de preços
#            1 - R$ 1.99
#            2 - R$ 3.98
#            3 - R$ 5.97
#            50 - R$ 99.50

print("Lojas Quase Dois - Tabela de preços")

for quantidade in range(1, 51):
    print(f"{quantidade} - R$ {quantidade * 1.99:.2f}")
