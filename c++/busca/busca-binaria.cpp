/*
 * Busca binária no catálogo de frutas do diabo
 * ---------------------------------------------------------------------------
 * Contexto : Vegapunk consulta um catálogo de frutas do diabo (Akuma no Mi).
 *            Cada fruta tem um código inteiro, como 7 para a Mera Mera no Mi.
 *            Os códigos deste exercício são fictícios.
 * Objetivo : verificar se o código x existe em um vetor ORDENADO (crescente),
 *            dividindo a região de busca ao meio a cada passo.
 *            Invariante do laço: v[esq] < x <= v[dir], com esq = -1 e dir = n
 *            nas extremidades (posições imaginárias antes e depois do vetor).
 * Entrada  : o código x da fruta (o vetor está fixo no código:
 *            1 3 5 7 9 11 13).
 * Saída    : informa se x foi encontrado ou não.
 * Exemplo  : Entrada: 7  ->  7 foi encontrado no catalogo.
 *            Entrada: 8  ->  8 nao foi encontrado no catalogo.
 */

#include <iostream>
using namespace std;

// Devolve true se x está em v[0..n-1]. Pré-condição: v está em ordem crescente.
bool busca_binaria(int v[], int n, int x) {
    int esq = -1;                       // v[esq] < x  (-1 = "antes" do vetor)
    int dir = n;                        // x <= v[dir] (n = "depois" do vetor)

    while (esq < dir - 1) {
        int meio = (esq + dir) / 2;
        if (v[meio] < x) {
            esq = meio;                 // x está à direita de meio
        } else {
            dir = meio;                 // x está em meio ou à esquerda
        }
    }

    // dir é a menor posição com v[dir] >= x; só resta conferir se é igual a x
    return dir < n && v[dir] == x;
}

int main() {
    int codigos[] = {1, 3, 5, 7, 9, 11, 13};  // códigos fictícios em ordem crescente
    int n = 7;
    int codigo;

    cout << "Catalogo de Akuma no Mi (codigos em ordem): ";
    for (int i = 0; i < n; i++) {
        cout << codigos[i] << " ";
    }
    cout << endl;

    cout << "Codigo da fruta procurada: ";
    cin >> codigo;

    if (busca_binaria(codigos, n, codigo)) {
        cout << codigo << " foi encontrado no catalogo." << endl;
    } else {
        cout << codigo << " nao foi encontrado no catalogo." << endl;
    }

    return 0;
}
