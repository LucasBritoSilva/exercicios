# Extração de e-mail de um texto
# ---------------------------------------------------------------------------
# Objetivo : encontrar o endereço de e-mail de um texto que tem apenas um e não
#            usa "@" em outro lugar.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o endereço encontrado.
# Exemplo  : Saída:
#            E-mail encontrado: qualquercoisa@gmail.com

texto_email = """Prezados,
Favor encaminhar documentação para o email qualquercoisa@gmail.com
Obrigado"""

for trecho in texto_email.split():
    if "@" in trecho:
        print(f"E-mail encontrado: {trecho.strip('.,;:()<>')}")
