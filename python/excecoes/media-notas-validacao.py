# Média de notas com validação
# ---------------------------------------------------------------------------
# Objetivo: calcular a média de um aluno validando as notas informadas.
# Entrada : três notas entre 0 e 10.
# Saída   : média final e situação do aluno.
# Exemplo : notas 8, 7 e 9 -> média 8.0 -> Aprovado.

notas = []

while len(notas) < 3:
    try:
        nota = float(input(f"Digite a {len(notas) + 1}ª nota: "))

        if not 0 <= nota <= 10:
            raise ValueError("A nota deve estar entre 0 e 10.")

    except ValueError as erro:
        print(f"Entrada inválida: {erro}")

    else:
        notas.append(nota)

media = sum(notas) / len(notas)

print(f"\nMédia: {media:.2f}")

if media >= 7:
    print("Situação: Aprovado")
elif media >= 5:
    print("Situação: Recuperação")
else:
    print("Situação: Reprovado")
