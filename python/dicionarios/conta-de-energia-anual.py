# Conta de energia de um escritório
# ---------------------------------------------------------------------------
# Objetivo : calcular o valor da conta de cada mês (consumo x multiplicador da
#            bandeira x preço do kWh) e o total do ano.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o valor de cada mês e o total anual.
# Exemplo  : Saída (resumo):
#            Mês 1: R$ 1040.00
#            Mês 2: R$ 910.00
#            Mês 3: R$ 549.25
#            Mês 4: R$ 591.50
#            Mês 5: R$ 260.00
#            Mês 6: R$ 286.00
#            Mês 7: R$ 325.00
#            Mês 8: R$ 377.00
#            Mês 9: R$ 468.00
#            Mês 10: R$ 490.10
#            Mês 11: R$ 507.00
#            Mês 12: R$ 507.00
#            Total no ano: R$ 6310.85

bandeiras_tarifarias = [
    'vermelha', 'vermelha', 'amarela', 'amarela', 'verde', 'verde', 'verde',
    'verde', 'verde', 'amarela', 'amarela', 'amarela',
]
consumo_kwh = [400, 350, 325, 350, 200, 220, 250, 290, 360, 290, 300, 300]
preco_kwh = 1.3
multiplicador = {'vermelha': 2, 'amarela': 1.3, 'verde': 1}

total = 0

for mes in range(12):
    valor = consumo_kwh[mes] * multiplicador[bandeiras_tarifarias[mes]] * preco_kwh
    total += valor
    print(f"Mês {mes + 1}: R$ {valor:.2f}")

print(f"Total no ano: R$ {total:.2f}")
