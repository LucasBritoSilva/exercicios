# Crescimento populacional
# ---------------------------------------------------------------------------
# Objetivo : calcular em quantos anos a população do país A (80000 habitantes,
#            3% ao ano) iguala ou ultrapassa a do país B (200000 habitantes,
#            1.5% ao ano).
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a quantidade de anos.
# Exemplo  : Saída:
#            A população A iguala ou ultrapassa a população B em 63 anos

populacao_a = 80000
populacao_b = 200000
anos = 0

while populacao_a < populacao_b:
    populacao_a *= 1.03
    populacao_b *= 1.015
    anos += 1

print(f"A população A iguala ou ultrapassa a população B em {anos} anos")
