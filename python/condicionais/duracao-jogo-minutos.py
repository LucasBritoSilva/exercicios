# Duração de um jogo em horas e minutos
# ---------------------------------------------------------------------------
# Objetivo : calcular quanto durou um jogo que pode atravessar a meia-noite.
#            Horários iguais significam uma duração de 24 horas.
# Entrada  : hora inicial, minuto inicial, hora final e minuto final, na mesma
#            linha.
# Saída    : "O JOGO DUROU X HORA(S) E Y MINUTO(S)".
# Exemplo  : Entrada:
#            7 8 9 10
#            Saída:
#            O JOGO DUROU 2 HORA(S) E 2 MINUTO(S)

hora_inicial, minuto_inicial, hora_final, minuto_final = map(int, input().split())

# Converte os dois horários para minutos desde a meia-noite
inicio = hora_inicial * 60 + minuto_inicial
fim = hora_final * 60 + minuto_final

# Um dia tem 1440 minutos: o resto da divisão resolve a virada do dia
duracao = (fim - inicio) % 1440

if duracao == 0:
    duracao = 1440

print(f"O JOGO DUROU {duracao // 60} HORA(S) E {duracao % 60} MINUTO(S)")
