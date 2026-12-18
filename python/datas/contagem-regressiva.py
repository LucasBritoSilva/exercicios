# Contagem regressiva para um evento
# ---------------------------------------------------------------------------
# Objetivo : contar de 10 até 0, com uma pausa de um segundo entre os números,
#            usando a biblioteca time.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : os números de 10 a 0, um por linha, e o aviso de início.
# Exemplo  : Saída:
#            10
#            9
#            8
#            7
#            6
#            5
#            4
#            3
#            2
#            1
#            0
#            Começou!

import time

for segundos in range(10, -1, -1):
    print(segundos)

    if segundos > 0:
        time.sleep(1)

print("Começou!")
