# Exportação e consulta de produtos em JSON
# ---------------------------------------------------------------------------
# Objetivo: salvar produtos em JSON e recuperar os dados armazenados.
# Entrada : lista de produtos com preço e quantidade.
# Saída   : arquivo JSON e valor total do estoque.
# Exemplo : 10 teclados de R$ 120.00 -> R$ 1200.00.

import json
from pathlib import Path

caminho = Path(__file__).parent / "produtos.json"

produtos = [
    {"nome": "Teclado", "preco": 120.00, "quantidade": 10},
    {"nome": "Mouse", "preco": 60.00, "quantidade": 15},
    {"nome": "Monitor", "preco": 850.00, "quantidade": 3}
]

# Salva os produtos no arquivo JSON.
with open(caminho, "w", encoding="utf-8") as arquivo:
    json.dump(produtos, arquivo, indent=4, ensure_ascii=False)

# Recupera os produtos armazenados.
with open(caminho, "r", encoding="utf-8") as arquivo:
    estoque = json.load(arquivo)

valor_total = 0

for produto in estoque:
    subtotal = produto["preco"] * produto["quantidade"]
    valor_total += subtotal

    print(f"{produto['nome']}: R$ {subtotal:.2f}")

print(f"\nValor total do estoque: R$ {valor_total:.2f}")
