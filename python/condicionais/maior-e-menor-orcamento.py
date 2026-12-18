# Maior e menor de três orçamentos
# ---------------------------------------------------------------------------
# Objetivo : ler três orçamentos e mostrar o maior e o menor, inclusive quando
#            houver empate.
# Entrada  : três valores reais, um por linha.
# Saída    : o maior e o menor orçamento com 2 casas decimais.
# Exemplo  : Entrada:
#            700
#            300
#            700
#            Saída:
#            O maior orçamento é R$ 700.00
#            O menor orçamento é R$ 300.00

orcamento1 = float(input("Primeiro orçamento: "))
orcamento2 = float(input("Segundo orçamento: "))
orcamento3 = float(input("Terceiro orçamento: "))

if orcamento1 >= orcamento2 and orcamento1 >= orcamento3:
    maior = orcamento1
elif orcamento2 >= orcamento3:
    maior = orcamento2
else:
    maior = orcamento3

if orcamento1 <= orcamento2 and orcamento1 <= orcamento3:
    menor = orcamento1
elif orcamento2 <= orcamento3:
    menor = orcamento2
else:
    menor = orcamento3

print(f"O maior orçamento é R$ {maior:.2f}")
print(f"O menor orçamento é R$ {menor:.2f}")
