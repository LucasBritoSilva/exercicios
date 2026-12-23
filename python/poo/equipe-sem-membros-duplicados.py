# Equipe sem membros duplicados
# ---------------------------------------------------------------------------
# Objetivo : criar Equipe(nome) com _membros, uma lista inicialmente vazia.
#            Implementar adicionar(nome) e remover(nome), retornando True no
#            sucesso ou False para nome duplicado ou ausente, respectivamente.
#            Comparar nomes exatamente como recebidos. Criar a propriedade
#            membros retornando uma cópia da lista para impedir alterações
#            externas na coleção interna por meio dessa propriedade.
# Entrada  : nenhuma; criar Equipe("Dev"), adicionar "Ana", adicionar
#            "Bruno", tentar adicionar "Ana" e tentar remover "Carlos".
#            Depois, obter uma cópia com equipe.membros e adicionar "Eva"
#            apenas nessa cópia. Consultar equipe.membros novamente.
# Saída    : retornos das quatro operações e a lista interna consultada
#            pela propriedade depois da alteração da cópia.
# Exemplo  : Saída:
#            True
#            True
#            False
#            False
#            ['Ana', 'Bruno']

class Equipe:
    def __init__(self, nome):
        self.nome = nome
        self._membros = []

    @property
    def membros(self):
        # TODO: retorne uma cópia, sem expor a lista interna.
        pass

    def adicionar(self, nome):
        pass

    def remover(self, nome):
        pass


# TODO: execute o cenário e confirme que Eva não entrou na equipe.
