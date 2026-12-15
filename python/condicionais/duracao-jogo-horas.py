# Duração de um jogo em horas
# ---------------------------------------------------------------------------
# Objetivo : calcular quanto durou um jogo que pode atravessar a meia-noite.
#            Horários iguais significam uma duração de 24 horas.
# Entrada  : hora inicial e hora final (inteiros) na mesma linha.
# Saída    : "O JOGO DUROU X HORA(S)".
# Exemplo  : Entrada:
#            16 2
#            Saída:
#            O JOGO DUROU 10 HORA(S)

inicio, fim = map(int, input().split())

# O resto da divisão por 24 resolve a virada do dia
duracao = (fim - inicio) % 24

if duracao == 0:
    duracao = 24

print(f"O JOGO DUROU {duracao} HORA(S)")
