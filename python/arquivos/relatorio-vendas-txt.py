# Relatório de vendas em TXT
# ---------------------------------------------------------------------------
# Objetivo: calcular o faturamento das vendas e gerar um relatório.
# Entrada : produtos, preços e quantidades vendidas.
# Saída   : arquivo de texto com os valores individuais e totais.
# Exemplo : 5 teclados de R$ 120.00 -> R$ 600.00.

from pathlib import Path

vendas = {
    "Teclado": {"preco": 120.00, "quantidade": 5},
    "Mouse": {"preco": 60.00, "quantidade": 8},
    "Monitor": {"preco": 850.00, "quantidade": 2}
}

caminho = Path(__file__).parent / "relatorio.txt"
faturamento = 0

with open(caminho, "w", encoding="utf-8") as arquivo:
    arquivo.write("===== RELATÓRIO DE VENDAS =====\n\n")

    for produto, dados in vendas.items():
        subtotal = dados["preco"] * dados["quantidade"]
        faturamento += subtotal

        arquivo.write(f"Produto: {produto}\n")
        arquivo.write(f"Quantidade: {dados['quantidade']}\n")
        arquivo.write(f"Subtotal: R$ {subtotal:.2f}\n\n")

    arquivo.write(f"Faturamento total: R$ {faturamento:.2f}")

print("Relatório gerado com sucesso.")

with open(caminho, "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
