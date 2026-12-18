# Leitura de uma nota válida
# ---------------------------------------------------------------------------
# Objetivo : pedir uma nota entre 0 e 10, repetindo o pedido enquanto o valor
#            for inválido.
# Entrada  : notas (reais), uma por linha, até uma ser aceita.
# Saída    : um aviso para cada valor inválido e a nota aceita.
# Exemplo  : Entrada:
#            12
#            -1
#            8
#            Saída:
#            Nota inválida
#            Nota inválida
#            Nota registrada: 8.0

nota = float(input("Informe uma nota entre 0 e 10: "))

while nota < 0 or nota > 10:
    print("Nota inválida")
    nota = float(input("Informe uma nota entre 0 e 10: "))

print(f"Nota registrada: {nota}")
