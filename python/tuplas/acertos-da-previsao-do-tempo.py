# Acertos da previsão do tempo
# ---------------------------------------------------------------------------
# Objetivo : contar em quantas cidades a previsão acertou. Cada tupla tem
#            mínima estimada, máxima estimada, mínima real e máxima real; erra
#            se a mínima real ficar abaixo da estimada ou a máxima real acima.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a quantidade de acertos e de erros.
# Exemplo  : Saída:
#            Acertos: 4
#            Erros: 4

dic_temperaturas = {
    'São Paulo': (15, 23, 16, 22),
    'Rio de Janeiro': (21, 25, 20, 25),
    'Belo Horizonte': (19, 22, 19, 22),
    'Brasília': (23, 25, 19, 21),
    'Porto Alegre': (13, 19, 14, 18),
    'Natal': (25, 28, 24, 28),
    'Salvador': (22, 29, 23, 30),
    'Manaus': (23, 27, 23, 26),
}

acertos = 0
erros = 0

for cidade, temperaturas in dic_temperaturas.items():
    minima_estimada, maxima_estimada, minima_real, maxima_real = temperaturas

    if minima_real < minima_estimada or maxima_real > maxima_estimada:
        erros += 1
    else:
        acertos += 1

print(f"Acertos: {acertos}")
print(f"Erros: {erros}")
