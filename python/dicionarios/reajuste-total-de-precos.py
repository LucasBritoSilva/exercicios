# Valor total do reajuste de preços
# ---------------------------------------------------------------------------
# Objetivo : manter um dicionário com os preços originais e outro com os novos
#            (até 1000: 10% | até 2000: 15% | acima: 20%) e calcular o total do
#            reajuste em reais.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : os dois dicionários e o total do reajuste.
# Exemplo  : Saída (resumo):
#            Preços originais: {'celular': 1500, 'camera': 1000, 'fone de o ...
#            Preços novos: {'celular': 1725.0, 'camera': 1100.0, 'fone de o ...
#            Total do reajuste: R$ 1005.00

precos = {"celular": 1500, "camera": 1000, "fone de ouvido": 800, "monitor": 3000}
novos_precos = {}

for produto, preco in precos.items():
    if preco <= 1000:
        novos_precos[produto] = round(preco * 1.10, 2)
    elif preco <= 2000:
        novos_precos[produto] = round(preco * 1.15, 2)
    else:
        novos_precos[produto] = round(preco * 1.20, 2)

reajuste_total = sum(novos_precos.values()) - sum(precos.values())

print(f"Preços originais: {precos}")
print(f"Preços novos: {novos_precos}")
print(f"Total do reajuste: R$ {reajuste_total:.2f}")
