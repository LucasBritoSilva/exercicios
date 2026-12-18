# Franquias que concentram os funcionários
# ---------------------------------------------------------------------------
# Objetivo : ordenar as franquias por número de funcionários e listar as
#            maiores que, juntas, representam 80% da rede, incluindo a que
#            completa esse valor. Franquias empatadas seguem a ordem inversa do
#            nome.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o ranking e o grupo que soma 80%.
# Exemplo  : Saída (resumo):
#            Loja D: 25000
#            Loja A: 25000
#            Loja B: 10000
#            Grupo com 80% dos funcionários: Loja D, Loja A, Loja B

franquias = [
    (25000, 'Loja A'), (10000, 'Loja B'), (500, 'Loja C'), (25000, 'Loja D'),
    (1200, 'Loja E'), (400, 'Loja F'), (200, 'Loja G'), (15, 'Loja H'),
    (200, 'Loja I'), (15, 'Loja J'), (200, 'Loja K'), (15, 'Loja L'),
    (200, 'Loja M'), (15, 'Loja N'),
]

total = 0

for funcionarios, loja in franquias:
    total += funcionarios

acumulado = 0
grupo = []

print("Ranking de franquias:")

for funcionarios, loja in sorted(franquias, reverse=True):
    print(f"{loja}: {funcionarios}")

    if acumulado < total * 0.8:
        grupo.append(loja)
        acumulado += funcionarios

print(f"Grupo com 80% dos funcionários: {', '.join(grupo)}")
