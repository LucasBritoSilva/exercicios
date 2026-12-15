# Castigo na mesada
# ---------------------------------------------------------------------------
# Objetivo : descontar um percentual da mesada conforme a faixa:
#            até 9.99: 5% | até 19.99: 10% | até 39.99: 20% |
#            até 99.99: 40% | a partir de 100.00: 50%.
#            O valor 100.00 exato entra na última faixa, para que as faixas
#            fiquem contínuas.
# Entrada  : o valor da mesada (real).
# Saída    : a nova mesada e o castigo com 2 casas decimais e o percentual
#            inteiro.
# Exemplo  : Entrada:
#            10.00
#            Saída:
#            Nova mesada: 9.00
#            Valor do castigo: 1.00
#            Em percentual: 10 %

mesada = float(input())

if mesada < 10:
    percentual = 5
elif mesada < 20:
    percentual = 10
elif mesada < 40:
    percentual = 20
elif mesada < 100:
    percentual = 40
else:
    percentual = 50

castigo = mesada * percentual / 100

print(f"Nova mesada: {mesada - castigo:.2f}")
print(f"Valor do castigo: {castigo:.2f}")
print(f"Em percentual: {percentual} %")
