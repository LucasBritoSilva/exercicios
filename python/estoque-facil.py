# Consulta de estoque com menu
# ---------------------------------------------------------------------------
# Objetivo : consultar um estoque de produtos já cadastrados no código (nome,
#            preço e quantidade): listar todos, buscar por parte do nome e
#            calcular o valor total em estoque.
# Entrada  : a opção do menu (1 = listar, 2 = buscar, 3 = valor total,
#            0 = sair). Na busca, também é pedido o nome ou parte dele, sem
#            diferenciar maiúsculas de minúsculas.
# Saída    : o menu e o resultado de cada opção, até o usuário sair.
# Exemplo  : Entrada:
#            2
#            mouse
#            0
#            Saída (resumo):
#            --- 1 resultado(s) para 'mouse' ---
#            [102] Mouse Sem Fio          R$    89.50  |  Qtd:  40
#            Encerrando. Até logo!

# Estoque fixo: a chave do dicionário é o código do produto
produtos = {
    101: {"nome": "Teclado Mecânico", "preco": 249.90, "quantidade": 15},
    102: {"nome": "Mouse Sem Fio", "preco": 89.50, "quantidade": 40},
    103: {"nome": "Monitor 24 Polegadas", "preco": 899.00, "quantidade": 8},
    104: {"nome": "Webcam Full HD", "preco": 179.90, "quantidade": 12},
    105: {"nome": "Headset Gamer", "preco": 159.00, "quantidade": 20},
    106: {"nome": "Cabo HDMI 2m", "preco": 24.90, "quantidade": 60},
}


# Monta a linha de um produto com as colunas alinhadas
def formatar_produto(codigo, dados):
    return (
        f"[{codigo}] {dados['nome']:<22} "
        f"R$ {dados['preco']:>8.2f}  |  Qtd: {dados['quantidade']:>3}"
    )


# Mostra todos os produtos cadastrados
def listar_todos(estoque):
    print("\n--- Todos os produtos ---")
    linhas = [formatar_produto(cod, d) for cod, d in estoque.items()]
    print("\n".join(linhas))


# Mostra os produtos cujo nome contém o trecho digitado
def buscar_por_nome(estoque):
    termo = input("\nDigite parte do nome: ").strip().lower()
    if not termo:
        print("Busca vazia.")
        return

    encontrados = {
        cod: d for cod, d in estoque.items() if termo in d["nome"].lower()
    }

    if encontrados:
        print(f"\n--- {len(encontrados)} resultado(s) para '{termo}' ---")
        for cod, d in encontrados.items():
            print(formatar_produto(cod, d))
    else:
        print(f"Nenhum produto encontrado com '{termo}'.")


# Soma preço x quantidade de todos os produtos
def mostrar_valor_total(estoque):
    total = sum(d["preco"] * d["quantidade"] for d in estoque.values())
    print(f"\nValor total em estoque: R$ {total:,.2f}")


# Mostra as opções disponíveis
def exibir_menu():
    print("\n===== ESTOQUE FÁCIL =====")
    print("1 - Listar todos os produtos")
    print("2 - Buscar por nome")
    print("3 - Valor total em estoque")
    print("0 - Sair")


# Repete o menu até o usuário escolher sair
def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            listar_todos(produtos)
        elif opcao == "2":
            buscar_por_nome(produtos)
        elif opcao == "3":
            mostrar_valor_total(produtos)
        elif opcao == "0":
            print("Encerrando. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()