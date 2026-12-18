# Dia da semana pelo número
# ---------------------------------------------------------------------------
# Objetivo : mostrar o dia correspondente a um número de 1 (Domingo) a 7
#            (Sábado).
# Entrada  : um número inteiro.
# Saída    : o nome do dia ou "Valor inválido".
# Exemplo  : Entrada:
#            2
#            Saída:
#            Segunda-feira

dia = int(input("Informe um número de 1 a 7: "))

if dia == 1:
    print("Domingo")
elif dia == 2:
    print("Segunda-feira")
elif dia == 3:
    print("Terça-feira")
elif dia == 4:
    print("Quarta-feira")
elif dia == 5:
    print("Quinta-feira")
elif dia == 6:
    print("Sexta-feira")
elif dia == 7:
    print("Sábado")
else:
    print("Valor inválido")
