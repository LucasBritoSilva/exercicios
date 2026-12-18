# Médias dos alunos
# ---------------------------------------------------------------------------
# Objetivo : criar a lista com a média de cada aluno, mostrar cada média e
#            contar os alunos com média maior que 7, como diz o enunciado.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a média de cada aluno com 2 casas decimais e a contagem.
# Exemplo  : Saída:
#            José: 8.75
#            Joana: 6.50
#            Maria: 10.00
#            Carla: 6.75
#            Mauricio: 6.25
#            Andre: 7.25
#            Tiago: 7.50
#            Enzo: 6.50
#            Amanda: 7.50
#            Alessandra: 4.25
#            5 alunos com média maior que 7

alunos = ["José", "Joana", "Maria", "Carla", "Mauricio", "Andre", "Tiago", "Enzo",
          "Amanda", "Alessandra"]
notas = [
    [10, 9, 8, 8],
    [9, 7, 6, 4],
    [10, 10, 10, 10],
    [5, 3, 10, 9],
    [7, 6, 6, 6],
    [7, 7, 8, 7],
    [7, 7, 7, 9],
    [8, 5, 6, 7],
    [10, 9, 7, 4],
    [10, 1, 3, 3],
]

medias = []

for notas_do_aluno in notas:
    medias.append(sum(notas_do_aluno) / len(notas_do_aluno))

acima_de_sete = 0

for posicao in range(len(alunos)):
    print(f"{alunos[posicao]}: {medias[posicao]:.2f}")

    if medias[posicao] > 7:
        acima_de_sete += 1

print(f"{acima_de_sete} alunos com média maior que 7")
