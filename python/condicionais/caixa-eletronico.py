# Caixa eletrônico
# ---------------------------------------------------------------------------
# Objetivo : decompor um saque de 10 a 600 reais nas notas de 100, 50, 10, 5 e
#            1, usando a menor quantidade de notas.
# Entrada  : o valor do saque (inteiro).
# Saída    : a quantidade de cada nota utilizada ou o aviso de valor fora do
#            limite.
# Exemplo  : Entrada:
#            399
#            Saída:
#            3 nota(s) de R$ 100
#            1 nota(s) de R$ 50
#            4 nota(s) de R$ 10
#            1 nota(s) de R$ 5
#            4 nota(s) de R$ 1

valor = int(input("Valor do saque: "))

if valor < 10 or valor > 600:
    print("O saque deve ser de 10 a 600 reais.")
else:
    notas100 = valor // 100
    resto = valor % 100
    notas50 = resto // 50
    resto = resto % 50
    notas10 = resto // 10
    resto = resto % 10
    notas5 = resto // 5
    notas1 = resto % 5

    if notas100 > 0:
        print(f"{notas100} nota(s) de R$ 100")
    if notas50 > 0:
        print(f"{notas50} nota(s) de R$ 50")
    if notas10 > 0:
        print(f"{notas10} nota(s) de R$ 10")
    if notas5 > 0:
        print(f"{notas5} nota(s) de R$ 5")
    if notas1 > 0:
        print(f"{notas1} nota(s) de R$ 1")
