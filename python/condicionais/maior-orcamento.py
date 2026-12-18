# Maior de três orçamentos
# ---------------------------------------------------------------------------
# Objetivo : ler o orçamento de 3 empresas e mostrar o maior deles, inclusive
#            quando houver empate.
# Entrada  : três valores reais, um por linha.
# Saída    : o maior orçamento com 2 casas decimais.
# Exemplo  : Entrada:
#            500
#            900
#            900
#            Saída:
#            O maior orçamento é R$ 900.00

orcamento1 = float(input("Primeiro orçamento: "))
orcamento2 = float(input("Segundo orçamento: "))
orcamento3 = float(input("Terceiro orçamento: "))

if orcamento1 >= orcamento2 and orcamento1 >= orcamento3:
    maior = orcamento1
elif orcamento2 >= orcamento3:
    maior = orcamento2
else:
    maior = orcamento3

print(f"O maior orçamento é R$ {maior:.2f}")
