# Conversão e atualização de dados JSON
# ---------------------------------------------------------------------------
# Objetivo: converter e modificar dados entre JSON e objetos Python.
# Entrada : string JSON contendo informações de produtos.
# Saída   : string JSON com os dados atualizados.
# Exemplo : atualizar o estoque de um teclado de 10 para 15 unidades.

import json

dados_json = """
{
    "produtos": [
        {"nome": "Teclado", "quantidade": 10},
        {"nome": "Mouse", "quantidade": 20}
    ]
}
"""

# Converte a string JSON em um dicionário Python.
dados = json.loads(dados_json)

print("Estoque original:")

for produto in dados["produtos"]:
    print(f"{produto['nome']}: {produto['quantidade']} unidades")

# Atualiza a quantidade dos produtos.
for produto in dados["produtos"]:
    produto["quantidade"] += 5

# Converte o dicionário atualizado em uma string JSON.
novo_json = json.dumps(dados, indent=4, ensure_ascii=False)

print("\nJSON atualizado:")
print(novo_json)
