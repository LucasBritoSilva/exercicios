produtos = {
    101: {"nome": "Teclado Mecânico", "preco": 249.90, "quantidade": 15},
    102: {"nome": "Mouse Sem Fio", "preco": 89.50, "quantidade": 40},
    103: {"nome": "Monitor 24 Polegadas", "preco": 899.00, "quantidade": 8},
    104: {"nome": "Webcam Full HD", "preco": 179.90, "quantidade": 12},
    105: {"nome": "Headset Gamer", "preco": 159.00, "quantidade": 20},
    106: {"nome": "Cabo HDMI 2m", "preco": 24.90, "quantidade": 60},
}


def formatar_produto(codigo, dados):
    return (
        f"[{codigo}] {dados['nome']:<22} "
        f"R$ {dados['preco']:>8.2f}  |  Qtd: {dados['quantidade']:>3}"
    )


def listar_todos(estoque):
    print("\n--- Todos os produtos ---")
    linhas = [formatar_produto(cod, d) for cod, d in estoque.items()]
    print("\n".join(linhas))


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


def mostrar_valor_total(estoque):
    total = sum(d["preco"] * d["quantidade"] for d in estoque.values())
    print(f"\nValor total em estoque: R$ {total:,.2f}")


def exibir_menu():
    print("\n===== ESTOQUE FÁCIL =====")
    print("1 - Listar todos os produtos")
    print("2 - Buscar por nome")
    print("3 - Valor total em estoque")
    print("0 - Sair")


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