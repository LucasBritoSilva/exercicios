# Cadastro de produtos em uma lista
# ---------------------------------------------------------------------------
# Objetivo : cadastrar um produto sem diferenciar maiúsculas de minúsculas e
#            sem repetir os que já existem.
# Entrada  : o nome do produto.
# Saída    : a confirmação e a lista completa, ou o aviso de produto já
#            existente.
# Exemplo  : Entrada:
#            Teclado
#            Saída:
#            Produto teclado cadastrado com sucesso
#            ['celular', 'camera', 'fone de ouvido', 'monitor', 'teclado']

produtos = ["celular", "camera", "fone de ouvido", "monitor"]

produto = input("Produto a cadastrar: ").strip().lower()

if produto in produtos:
    print("Produto já existente, tente novamente")
else:
    produtos.append(produto)
    print(f"Produto {produto} cadastrado com sucesso")
    print(produtos)
