# Analisador de texto sem tratamento de pontuação
# ---------------------------------------------------------------------------
# Objetivo : versão da primeira lista de revisão: contar as palavras separadas
#            por espaço, sem tratar a pontuação, e a frequência de cada
#            caractere que não é espaço, em minúsculas, como no exemplo do
#            enunciado. A função analisar_texto recebe o texto e retorna a
#            contagem e os dois dicionários.
# Entrada  : uma linha de texto.
# Saída    : a contagem de palavras e as duas frequências.
# Exemplo  : Entrada:
#            Olá mundo! Este é um teste. Olá novamente.
#            Saída (resumo):
#            Contagem de palavras: 8
#            Frequência de palavras: {'Olá': 2, 'mundo!': 1, 'Este': 1, 'é' ...
#            Frequência de letras: {'o': 4, 'l': 2, 'á': 2, 'm': 3, 'u': 2, ...


def analisar_texto(texto):
    palavras = texto.split()
    frequencia_palavras = {}
    frequencia_letras = {}

    for palavra in palavras:
        frequencia_palavras[palavra] = frequencia_palavras.get(palavra, 0) + 1

        for letra in palavra.lower():
            frequencia_letras[letra] = frequencia_letras.get(letra, 0) + 1

    return len(palavras), frequencia_palavras, frequencia_letras


texto = input("Digite um texto: ")
contagem, palavras, letras = analisar_texto(texto)

print(f"Contagem de palavras: {contagem}")
print(f"Frequência de palavras: {palavras}")
print(f"Frequência de letras: {letras}")
