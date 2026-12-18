# E-mail na lista de spam
# ---------------------------------------------------------------------------
# Objetivo : verificar se o e-mail digitado está na lista de spam definida no
#            código. A comparação é feita com o endereço completo, para que um
#            trecho de um endereço não seja considerado spam.
# Entrada  : um endereço de e-mail.
# Saída    : se o e-mail é ou não spam.
# Exemplo  : Entrada:
#            beltrano@gmail.com
#            Saída:
#            Esse e-mail é spam

emails_spam = "fulano@gmail.com,beltrano@gmail.com,ciclano@gmail.com"

email = input("Informe um e-mail: ").strip().lower()

if email in emails_spam.split(","):
    print("Esse e-mail é spam")
else:
    print("Esse e-mail não é spam")
