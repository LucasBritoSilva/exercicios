# Consulta e cadastro de preços
# ---------------------------------------------------------------------------
# Objetivo : consultar o preço de um produto e, se ele não existir, oferecer o
#            cadastro dele no dicionário.
# Entrada  : o nome do produto; se não existir, a resposta (sim ou não) e, para
#            cadastrar, o nome e o preço, um por linha.
# Saída    : o preço consultado ou o dicionário atualizado após o cadastro.
# Exemplo  : Entrada:
#            teclado
#            sim
#            teclado
#            150
#            Saída (resumo):
#            Produto não encontrado
#            {'celular': 1500, 'camera': 1000, 'fone de ouvido': 800, 'moni ...

precos = {"celular": 1500, "camera": 1000, "fone de ouvido": 800, "monitor": 2000}

produto = input("Nome do produto: ").strip().lower()

if produto in precos:
    print(f"O produto {produto} custa R${precos[produto]}")
else:
    print("Produto não encontrado")
    resposta = input("Deseja cadastrar o produto? (sim ou não): ").strip().lower()

    if resposta == "sim":
        novo_produto = input("Nome do produto: ").strip().lower()
        preco = float(input("Preço do produto: "))
        precos[novo_produto] = preco
        print(precos)
