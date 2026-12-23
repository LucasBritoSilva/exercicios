# Contador de visualizações
# ---------------------------------------------------------------------------
# Objetivo : criar a classe Video com titulo e visualizacoes, começando em
#            zero. Implementar assistir(quantidade=1), que soma a quantidade
#            ao contador da própria instância. Considere quantidades inteiras
#            positivas. Criar dois vídeos para verificar estados independentes.
# Entrada  : nenhuma; criar os vídeos "POO" e "SQL". No primeiro, chamar
#            assistir() e assistir(4). No segundo, chamar assistir(2).
# Saída    : título e quantidade final de visualizações de cada vídeo.
# Exemplo  : Saída:
#            POO: 5 visualizações
#            SQL: 2 visualizações

# TODO: implemente a classe e execute as chamadas indicadas.

class Video:
    def __init__(self, titulo, visualizacoes=0):
        self.titulo = titulo
        self.visualizacoes = visualizacoes

    def assistir(self, quantidade=1):
        self.visualizacoes += quantidade

poo = Video('POO')
sql = Video('SQL')

poo.assistir()
poo.assistir(4)
sql.assistir(2)

print(f"{poo.titulo}: {poo.visualizacoes} visualizações")
print(f"{sql.titulo}: {sql.visualizacoes} visualizações")