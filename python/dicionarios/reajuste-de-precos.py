# Reajuste de preços
# ---------------------------------------------------------------------------
# Objetivo : calcular o novo preço de cada produto: até 1000: 10% | acima de
#            1000 até 2000: 15% | acima de 2000: 20%.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o preço novo de cada produto com 2 casas decimais.
# Exemplo  : Saída:
#            celular: R$ 1725.00
#            camera: R$ 1100.00
#            fone de ouvido: R$ 880.00
#            monitor: R$ 3600.00

precos = {"celular": 1500, "camera": 1000, "fone de ouvido": 800, "monitor": 3000}

for produto, preco in precos.items():
    if preco <= 1000:
        novo_preco = preco * 1.10
    elif preco <= 2000:
        novo_preco = preco * 1.15
    else:
        novo_preco = preco * 1.20

    print(f"{produto}: R$ {novo_preco:.2f}")
