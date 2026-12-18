# Faixa etária de uma equipe
# ---------------------------------------------------------------------------
# Objetivo : calcular a média de idade de n pessoas e classificar a equipe: até
#            25: jovem | até 60: sênior | acima de 60: idosa.
# Entrada  : a quantidade de pessoas (inteiro maior que zero) e a idade de cada
#            uma, um valor por linha.
# Saída    : a média com 2 casas decimais e a classificação.
# Exemplo  : Entrada:
#            3
#            30
#            45
#            51
#            Saída:
#            Média de idade: 42.00
#            A equipe é sênior

quantidade = int(input("Quantas pessoas há na equipe? "))
total = 0

for pessoa in range(1, quantidade + 1):
    total += int(input(f"Idade da pessoa {pessoa}: "))

media = total / quantidade

print(f"Média de idade: {media:.2f}")

if media <= 25:
    print("A equipe é jovem")
elif media <= 60:
    print("A equipe é sênior")
else:
    print("A equipe é idosa")
