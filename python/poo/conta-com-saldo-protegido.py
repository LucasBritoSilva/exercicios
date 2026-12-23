# Conta com saldo protegido
# ---------------------------------------------------------------------------
# Objetivo : criar Conta(titular) com _saldo inicial zero e uma propriedade
#            saldo somente para leitura. Implementar depositar(valor) e
#            sacar(valor), retornando True no sucesso ou False na recusa.
#            Rejeitar valores menores ou iguais a zero e saques acima do
#            saldo, preservando o saldo nas recusas. Usar números válidos;
#            fora da classe, consultar saldo e operar somente pelos métodos.
# Entrada  : nenhuma; criar a conta de "Ana", depositar 200, sacar 50,
#            tentar sacar 300 e tentar depositar -10, nessa ordem.
# Saída    : retorno de cada operação e saldo final com duas casas decimais.
# Exemplo  : Saída:
#            True
#            True
#            False
#            False
#            Ana: R$ 150.00

class Conta:
    def __init__(self, titular):
        self.titular = titular
        self._saldo = 0

    @property
    def saldo(self):
        return self._saldo

    def depositar(self, valor):
        if valor <= 0:
            return False

        self._saldo += valor
        return True

    def sacar(self, valor):
        if valor <= 0 or valor > self._saldo:
            return False

        self._saldo -= valor
        return True


conta = Conta("Ana")

print(conta.depositar(200))
print(conta.sacar(50))
print(conta.sacar(300))
print(conta.depositar(-10))
print(f"{conta.titular}: R$ {conta.saldo:.2f}")