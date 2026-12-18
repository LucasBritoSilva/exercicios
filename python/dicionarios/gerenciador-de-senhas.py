# Gerenciador de senhas
# ---------------------------------------------------------------------------
# Objetivo : cadastrar e consultar logins em um dicionário, exigindo a senha
#            mestre do enunciado em cada operação, até o usuário sair. As
#            senhas são fictícias e ficam somente na memória.
# Entrada  : a operação (1: cadastrar, 2: consultar, 0: sair), a senha mestre
#            e, conforme a operação, o sistema, o login e a senha, um por
#            linha.
# Saída    : a confirmação do cadastro ou o login e a senha do sistema
#            escolhido.
# Exemplo  : Entrada:
#            2
#            errada
#            1
#            uh&g7fnsd8
#            Netflix
#            ana
#            segredo99
#            2
#            uh&g7fnsd8
#            Netflix
#            0
#            Saída (resumo):
#            Senha mestre incorreta
#            Senha cadastrada
#            Sistemas disponíveis: Gmail, Github, Cartão de Crédito, Portal ...
#            Login: ana | Senha: segredo99

gerenciador_senhas = {
    'Gmail': ('lira@emailfalso.com', 'minhasenha123'),
    'Github': ('pythonimpressionador', 'senhadoida'),
    'Cartão de Crédito': ('NumeroFalsodoCartao', '123456'),
    'Portal Hashtag': ('usuario@gmail.com', '123456'),
}

senha_mestre = "uh&g7fnsd8"

while True:
    opcao = input("1 - Cadastrar | 2 - Consultar | 0 - Sair: ").strip()

    if opcao == "0":
        break
    if opcao != "1" and opcao != "2":
        print("Opção inválida")
        continue
    if input("Senha mestre: ") != senha_mestre:
        print("Senha mestre incorreta")
        continue

    if opcao == "1":
        sistema = input("Nome do sistema: ")
        login = input("Login: ")
        senha = input("Senha: ")
        gerenciador_senhas[sistema] = (login, senha)
        print("Senha cadastrada")
    else:
        print(f"Sistemas disponíveis: {', '.join(gerenciador_senhas)}")
        sistema = input("Qual sistema deseja consultar? ")

        if sistema in gerenciador_senhas:
            login, senha = gerenciador_senhas[sistema]
            print(f"Login: {login} | Senha: {senha}")
        else:
            print("Sistema não encontrado")
