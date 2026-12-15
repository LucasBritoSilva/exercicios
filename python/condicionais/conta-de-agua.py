# Conta de água com cobrança progressiva
# ---------------------------------------------------------------------------
# Objetivo : calcular o valor da conta conforme o consumo. Até 10 m³ paga-se o
#            valor fixo de 7 reais; cada m³ de 11 a 30 custa mais 1 real; de 31
#            a 100, mais 2 reais; acima de 100, mais 5 reais. Cada tarifa vale
#            apenas para os m³ da própria faixa.
# Entrada  : o consumo em m³ (inteiro de 0 a 1000).
# Saída    : o valor inteiro da conta.
# Exemplo  : Entrada:
#            42
#            Saída:
#            51

consumo = int(input())

valor = 7

if consumo > 10:
    valor += min(consumo, 30) - 10      # m³ entre 11 e 30

if consumo > 30:
    valor += (min(consumo, 100) - 30) * 2  # m³ entre 31 e 100

if consumo > 100:
    valor += (consumo - 100) * 5        # m³ acima de 100

print(valor)
