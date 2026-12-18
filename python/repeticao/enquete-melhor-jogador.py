# Enquete do melhor jogador
# ---------------------------------------------------------------------------
# Objetivo : computar votos em jogadores de 1 a 23 e mostrar o total, os votos
#            e o percentual de cada jogador votado, em ordem de número, e o
#            melhor jogador (em empate, o de menor número). O percentual é
#            calculado pela função calcular_percentual, que recebe os votos do
#            jogador e o total de votos e retorna a porcentagem. O resultado
#            também é gravado em resultado-votacao.txt, na pasta do script.
# Entrada  : um número de camisa por linha; 0 encerra a votação.
# Saída    : o relatório da votação, também gravado no arquivo de texto.
# Exemplo  : Entrada:
#            9
#            10
#            9
#            10
#            11
#            10
#            50
#            9
#            9
#            0
#            Saída (resumo):
#            Enquete: Quem foi o melhor jogador?
#            Informe um valor entre 1 e 23 ou 0 para sair!
#            Resultado da votação:
#
#            Foram computados 8 votos.
#
#            Jogador         Votos           %
#            9               4               50,0%
#            10              3               37,5%
#            11              1               12,5%
#            O melhor jogador foi o número 9, com 4 votos, 50,0% do total.

from pathlib import Path


def calcular_percentual(votos_jogador, total_votos):
    return votos_jogador / total_votos * 100


def formatar_percentual(valor):
    return f"{valor:.1f}".replace(".", ",") + "%"


votos = [0] * 23

print("Enquete: Quem foi o melhor jogador?")

numero = int(input("Número do jogador (0=fim): "))

while numero != 0:
    if 1 <= numero <= 23:
        votos[numero - 1] += 1
    else:
        print("Informe um valor entre 1 e 23 ou 0 para sair!")

    numero = int(input("Número do jogador (0=fim): "))

total = sum(votos)

if total == 0:
    linhas = ["Nenhum voto foi computado."]
else:
    linhas = [
        "Resultado da votação:",
        "",
        f"Foram computados {total} votos.",
        "",
        f"{'Jogador':<16}{'Votos':<16}%",
    ]

    for posicao in range(23):
        if votos[posicao] > 0:
            percentual = formatar_percentual(calcular_percentual(votos[posicao], total))
            linhas.append(f"{posicao + 1:<16}{votos[posicao]:<16}{percentual}")

    maior = max(votos)
    melhor = votos.index(maior) + 1
    percentual = formatar_percentual(calcular_percentual(maior, total))
    linhas.append(
        f"O melhor jogador foi o número {melhor}, com {maior} votos, "
        f"{percentual} do total."
    )

relatorio = "\n".join(linhas)
print(relatorio)

arquivo = Path(__file__).with_name("resultado-votacao.txt")
arquivo.write_text(relatorio + "\n", encoding="utf-8")
