# Meses com temperatura acima da média nacional
# ---------------------------------------------------------------------------
# Objetivo : calcular a média nacional das temperaturas mensais e mostrar os
#            meses que ficaram acima dela.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a média com 2 casas decimais e os meses acima dela com a
#            temperatura.
# Exemplo  : Saída:
#            Média nacional: 25.83
#            Janeiro: 30 graus
#            Fevereiro: 29 graus
#            Março: 28 graus
#            Abril: 28 graus
#            Junho: 26 graus
#            Novembro: 27 graus
#            Dezembro: 32 graus

meses = [
    'Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho',
    'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro',
]
temperaturas = [30, 29, 28, 28, 25, 26, 20, 21, 19, 25, 27, 32]

media_nacional = sum(temperaturas) / len(temperaturas)

print(f"Média nacional: {media_nacional:.2f}")

for posicao in range(len(meses)):
    if temperaturas[posicao] > media_nacional:
        print(f"{meses[posicao]}: {temperaturas[posicao]} graus")
