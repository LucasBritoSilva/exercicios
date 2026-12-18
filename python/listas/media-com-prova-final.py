# Média com prova final
# ---------------------------------------------------------------------------
# Objetivo : calcular a média de quatro notas guardadas em uma lista. A partir
#            de 7 o aluno está aprovado; senão, faz a prova final, a nova média
#            é (média + final) / 2 e basta 5 para ser aprovado.
# Entrada  : quatro notas (reais) e, se a média for menor que 7, a nota da
#            prova final, um valor por linha.
# Saída    : as médias com 2 casas decimais e APROVADO ou REPROVADO.
# Exemplo  : Entrada:
#            5
#            6
#            4
#            5
#            5
#            Saída:
#            Média: 5.00
#            Nova média: 5.00
#            APROVADO

notas = []

for numero in range(1, 5):
    notas.append(float(input(f"Nota {numero}: ")))

media = sum(notas) / len(notas)

print(f"Média: {media:.2f}")

if media >= 7:
    print("APROVADO")
else:
    prova_final = float(input("Nota da prova final: "))
    media = (media + prova_final) / 2
    print(f"Nova média: {media:.2f}")

    if media >= 5:
        print("APROVADO")
    else:
        print("REPROVADO")
