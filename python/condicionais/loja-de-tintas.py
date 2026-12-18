# Loja de tintas
# ---------------------------------------------------------------------------
# Objetivo : calcular a compra de tinta (1 litro cobre 6 m²) em três situações:
#            só latas de 18 litros (R$ 80.00), só galões de 3.6 litros (R$
#            25.00) e uma mistura com 10% de folga. Na mistura, conforme a
#            explicação do enunciado, a sobra das latas inteiras é completada
#            com até 3 galões; se precisar de mais, compra-se mais uma lata,
#            que sai mais barata.
# Entrada  : a área a ser pintada em m² (real).
# Saída    : para cada situação, a quantidade de latas e galões e o preço.
# Exemplo  : Entrada:
#            642
#            Saída:
#            Só latas: 6 lata(s), R$ 480.00
#            Só galões: 30 galão(ões), R$ 750.00
#            Mistura: 6 lata(s) e 3 galão(ões), R$ 555.00

area = float(input("Área a ser pintada em m²: "))

litros = area / 6

latas = int(litros // 18)
if litros - latas * 18 > 0.000001:
    latas += 1

galoes = int(litros // 3.6)
if litros - galoes * 3.6 > 0.000001:
    galoes += 1

print(f"Só latas: {latas} lata(s), R$ {latas * 80:.2f}")
print(f"Só galões: {galoes} galão(ões), R$ {galoes * 25:.2f}")

litros_com_folga = litros * 1.1
latas_mistura = int(litros_com_folga // 18)
sobra = litros_com_folga - latas_mistura * 18

galoes_mistura = int(sobra // 3.6)
if sobra - galoes_mistura * 3.6 > 0.000001:
    galoes_mistura += 1

if galoes_mistura > 3:
    latas_mistura += 1
    galoes_mistura = 0

preco = latas_mistura * 80 + galoes_mistura * 25

print(f"Mistura: {latas_mistura} lata(s) e {galoes_mistura} galão(ões), R$ {preco:.2f}")
