# Analisador de URL
# ---------------------------------------------------------------------------
# Objetivo : separar uma URL em protocolo, domínio (sem o "www."), caminho e
#            parâmetros de busca.
# Entrada  : a URL completa, com "://".
# Saída    : o domínio, o protocolo, o caminho e cada parâmetro.
# Exemplo  : Entrada:
#            https://lp.hashtagtreinamentos.com/inscricao-intensivao-de-python-igfb?origemurl=curso&fonte=portal
#            Saída:
#            Domínio: lp.hashtagtreinamentos.com
#            Protocolo: HTTPS
#            Caminho: /inscricao-intensivao-de-python-igfb
#            Parâmetros de busca:
#            origemurl=curso
#            fonte=portal

url = input("Informe a URL: ").strip()

if "://" not in url:
    print("URL inválida")
else:
    protocolo, resto = url.split("://", 1)
    endereco, separador, busca = resto.partition("?")
    dominio, barra, caminho = endereco.partition("/")
    dominio = dominio.removeprefix("www.")

    print(f"Domínio: {dominio}")
    print(f"Protocolo: {protocolo.upper()}")
    print(f"Caminho: /{caminho}")

    if busca:
        print("Parâmetros de busca:")

        for parametro in busca.split("&"):
            print(parametro)
    else:
        print("Parâmetros de busca: nenhum")
