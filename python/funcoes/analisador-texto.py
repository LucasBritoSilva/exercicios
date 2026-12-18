# Analisador de texto
# ---------------------------------------------------------------------------
# Objetivo : contar as palavras, a frequência de cada palavra (sem a pontuação
#            das pontas) e de cada letra (em minúsculas). A função
#            analisar_texto recebe o texto e retorna a quantidade de palavras,
#            um Counter das palavras e um Counter das letras. O exemplo do
#            enunciado conta também os espaços como letras; aqui só letras são
#            contadas.
# Entrada  : uma linha de texto.
# Saída    : a contagem de palavras e as duas frequências.
# Exemplo  : Entrada:
#            Olá mundo! Este é um teste. Olá novamente.
#            Saída (resumo):
#            Contagem de palavras: 8
#            Frequência de palavras: Counter({'Olá': 2, 'mundo': 1, 'Este': ...
#            Frequência de letras: Counter({'e': 6, 'o': 4, 't': 4, 'm': 3, ...

import string
from collections import Counter


def analisar_texto(texto):
    palavras = []

    for trecho in texto.split():
        palavra = trecho.strip(string.punctuation)

        if palavra:
            palavras.append(palavra)

    letras = [letra for letra in texto.lower() if letra.isalpha()]

    return len(palavras), Counter(palavras), Counter(letras)


if __name__ == "__main__":
    texto = input("Digite um texto: ")
    contagem, frequencia_palavras, frequencia_letras = analisar_texto(texto)

    print(f"Contagem de palavras: {contagem}")
    print(f"Frequência de palavras: {frequencia_palavras}")
    print(f"Frequência de letras: {frequencia_letras}")
