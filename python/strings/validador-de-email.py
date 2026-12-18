# Validador de e-mail por regras
# ---------------------------------------------------------------------------
# Objetivo : validar um e-mail que precisa conter ".com" ou ".gov", ter "@",
#            ter mais de 5 caracteres e não ter espaços.
# Entrada  : o e-mail.
# Saída    : se o e-mail é válido ou inválido.
# Exemplo  : Entrada:
#            lira@gmail.com
#            Saída:
#            E-mail válido

email = input("Informe o e-mail: ")

tem_dominio = ".com" in email or ".gov" in email

if tem_dominio and "@" in email and len(email) > 5 and " " not in email:
    print("E-mail válido")
else:
    print("E-mail inválido")
