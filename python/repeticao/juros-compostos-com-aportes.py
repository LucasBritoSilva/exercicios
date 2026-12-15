# Juros compostos com aportes mensais
# ---------------------------------------------------------------------------
# Objetivo : simular um investimento mês a mês. Em cada mês os juros são
#            aplicados sobre o saldo e o aporte é somado em seguida (no fim do
#            mês), que é a ordem que reproduz os exemplos. O saldo não é
#            arredondado durante o cálculo.
# Entrada  : capital inicial (real), aporte mensal (real), taxa mensal em
#            percentual (real) e quantidade de anos (inteiro), um por linha.
# Saída    : total em aportes, total em rendimentos e total final, com 2 casas
#            decimais.
# Exemplo  : Entrada:
#            0.00
#            100.0
#            1.00
#            1
#            Saída:
#            Total em aportes: R$ 1200.00
#            Total em rendimentos: R$ 68.25
#            Total final em conta: R$ 1268.25

capital = float(input())
aporte = float(input())
taxa = float(input())
anos = int(input())

meses = anos * 12
saldo = capital

for mes in range(meses):
    saldo = saldo * (1 + taxa / 100) + aporte

# O capital inicial também conta como dinheiro aportado
total_aportes = capital + aporte * meses
rendimentos = saldo - total_aportes

print(f"Total em aportes: R$ {total_aportes:.2f}")
print(f"Total em rendimentos: R$ {rendimentos:.2f}")
print(f"Total final em conta: R$ {saldo:.2f}")
