# Peso ideal para homens e mulheres
# ---------------------------------------------------------------------------
# Objetivo : calcular o peso ideal a partir da altura pelas duas fórmulas do
#            enunciado: homens P = 72.7 * h - 58 e mulheres P = 62.1 * h -
#            44.7.
# Entrada  : a altura em metros (real).
# Saída    : o peso ideal de cada fórmula com 2 casas decimais.
# Exemplo  : Entrada:
#            1.70
#            Saída:
#            Homem: 65.59 kg
#            Mulher: 60.87 kg

altura = float(input("Informe a altura em metros: "))

peso_homem = 72.7 * altura - 58
peso_mulher = 62.1 * altura - 44.7

print(f"Homem: {peso_homem:.2f} kg")
print(f"Mulher: {peso_mulher:.2f} kg")
