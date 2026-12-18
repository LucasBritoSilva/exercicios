# Peso ideal pela altura
# ---------------------------------------------------------------------------
# Objetivo : calcular o peso ideal de uma pessoa com a fórmula P = 72.7 * h -
#            58.
# Entrada  : a altura em metros (real).
# Saída    : o peso ideal em kg com 2 casas decimais.
# Exemplo  : Entrada:
#            1.75
#            Saída:
#            Peso ideal: 69.23 kg

altura = float(input("Informe sua altura em metros: "))

peso = 72.7 * altura - 58

print(f"Peso ideal: {peso:.2f} kg")
