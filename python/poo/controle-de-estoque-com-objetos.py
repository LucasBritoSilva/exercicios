# Controle de estoque com objetos
# ---------------------------------------------------------------------------
# Objetivo : criar Produto(nome, quantidade), com repor(unidades) e
#            vender(unidades). Aceitar apenas inteiros positivos nas operações;
#            vender também exige estoque suficiente. Retornar True no sucesso
#            ou False na recusa, sem alterar o estoque em operações recusadas.
#            Considere a quantidade inicial um inteiro não negativo válido.
# Entrada  : nenhuma; criar Produto("Teclado", 10), vender 3, tentar vender
#            20, repor 5 e tentar repor 0, nessa ordem.
# Saída    : o retorno de cada operação e o estoque final.
# Exemplo  : Saída:
#            True
#            False
#            True
#            False
#            Teclado: 12 unidades

# TODO: mantenha as regras de estoque dentro dos métodos da classe.

class Produto:
    def __init__(self, nome, quantidade=0):
        self.nome = nome
        self.quantidade = quantidade

    def repor(self, unidades):
        if unidades <= 0:
            return False

        self.quantidade += unidades
        return True

    def vender(self, unidades):
        if unidades <= 0 or unidades > self.quantidade:
            return False

        self.quantidade -= unidades
        return True


teclado = Produto("Teclado", 10)

print(teclado.vender(3))
print(teclado.vender(20))
print(teclado.repor(5))
print(teclado.repor(0))
print(f"{teclado.nome}: {teclado.quantidade} unidades")