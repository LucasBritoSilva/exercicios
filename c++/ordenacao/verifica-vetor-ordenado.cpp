/*
 * Verifica se um vetor está ordenado
 * ---------------------------------------------------------------------------
 * Contexto : Robin confere os códigos das fichas de uma caixa de Ohara.
 *            Cópias da mesma ficha têm o mesmo código e podem ficar juntas.
 * Objetivo : ler um vetor de inteiros e informar se os elementos estão em
 *            ordem crescente (cada elemento é maior ou igual ao anterior).
 * Entrada  : 1) a quantidade n de fichas (de 1 a 100);
 *            2) os n códigos inteiros, separados por espaço ou Enter.
 * Saída    : "ORDENADO" ou "NAO ORDENADO".
 * Exemplo  : Entrada:  3
 *                      12 12 30
 *            Saída:    Arquivo de Ohara: ORDENADO (ordem crescente)
 *
 *            Entrada:  3
 *                      12 30 12
 *            Saída:    Arquivo de Ohara: NAO ORDENADO
 */

#include <iostream>
using namespace std;

const int MAX_ELEMENTOS = 100;   // capacidade máxima do vetor

// Devolve true se v[0] <= v[1] <= ... <= v[n-1].
bool verifica(int v[], int n) {
    for (int i = 0; i < n - 1; i++) {
        if (v[i + 1] < v[i]) {
            return false;                           // achou um par fora de ordem
        }
    }
    return true;
}

int main() {
    int n;
    int codigos[MAX_ELEMENTOS];

    cout << "Quantas fichas ha na caixa de Ohara (1 a " << MAX_ELEMENTOS << ")? ";
    while (!(cin >> n) || n < 1 || n > MAX_ELEMENTOS) {
        cin.clear();                                // limpa o estado de erro (ex.: digitou letras)
        cin.ignore(1000, '\n');                     // descarta o restante da linha
        cout << "Valor invalido. Digite uma quantidade de 1 a " << MAX_ELEMENTOS << ": ";
    }

    cout << "Digite os " << n << " codigos inteiros (separados por espaco ou Enter): ";
    for (int i = 0; i < n; i++) {
        cin >> codigos[i];
    }

    if (verifica(codigos, n)) {
        cout << "Arquivo de Ohara: ORDENADO (ordem crescente)" << endl;
    } else {
        cout << "Arquivo de Ohara: NAO ORDENADO" << endl;
    }

    return 0;
}
