# Cadastro de livros
# ---------------------------------------------------------------------------
# Objetivo : criar a classe Livro com titulo, autor e paginas, inicializados
#            em __init__. Criar dois objetos e alterar apenas o título do
#            primeiro para "Python na prática", sem modificar o segundo.
# Entrada  : nenhuma; criar Livro("Python básico", "Ana", 200) e
#            Livro("Banco de dados", "Carlos", 350) no código.
# Saída    : título, autor e número de páginas de cada livro após a alteração.
# Exemplo  : Saída:
#            Python na prática - Ana - 200 páginas
#            Banco de dados - Carlos - 350 páginas

# TODO: crie a classe, instancie os livros e mostre os atributos.

class Livro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

py = Livro('Python básico', 'Ana', 200)
sql = Livro('Banco de dados', 'Carlos', 350)

py.titulo = 'Python na prática'

print(f"{py.titulo} - {py.autor} - {py.paginas} páginas")
print(f"{sql.titulo} - {sql.autor} - {sql.paginas} páginas")