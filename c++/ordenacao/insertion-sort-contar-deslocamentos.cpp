/*
 * Insertion Sort com contagem de deslocamentos
 * ---------------------------------------------------------------------------
 * Contexto : no cais de Water 7, Franky quer ordenar as caixas por peso.
 *            Conte cada deslocamento para a direita durante a ordenação.
 * Objetivo : ordenar números inteiros em ordem CRESCENTE com o Insertion Sort e
 *            contar os deslocamentos (quantas vezes um elemento foi empurrado
 *            uma casa para a direita para abrir espaço para a chave).
 * Entrada  : 1) a quantidade n de caixas (de 1 a 100);
 *            2) os n pesos inteiros em kg, separados por espaço ou Enter.
 * Saída    : o vetor ordenado e o total de deslocamentos.
 * Exemplo  : Entrada:  5
 *                      50 40 30 20 10
 *            Saída:    Pesos em ordem crescente (kg): 10 20 30 40 50
 *                      Total de deslocamentos: 10
 */

#include <iostream>
using namespace std;

const int MAX_ELEMENTOS = 100;   // capacidade máxima do vetor

// Ordena v[0..n-1] em ordem crescente e devolve o total de deslocamentos.
int insertionSort(int v[], int n) {
    int deslocamentos = 0;

    for (int i = 1; i < n; i++) {
        int chave = v[i];                           // elemento a inserir na parte já ordenada
        int j = i - 1;

        while (j >= 0 && v[j] > chave) {            // abre espaço empurrando os maiores para a direita
            v[j + 1] = v[j];
            j--;
            deslocamentos++;
        }

        v[j + 1] = chave;                           // coloca a chave na posição correta
    }

    return deslocamentos;
}

int main() {
    int n;
    int pesos[MAX_ELEMENTOS];

    cout << "Quantas caixas ha no cais (1 a " << MAX_ELEMENTOS << ")? ";
    while (!(cin >> n) || n < 1 || n > MAX_ELEMENTOS) {
        cin.clear();                                // limpa o estado de erro (ex.: digitou letras)
        cin.ignore(1000, '\n');                     // descarta o restante da linha
        cout << "Valor invalido. Digite uma quantidade de 1 a " << MAX_ELEMENTOS << ": ";
    }

    cout << "Digite os " << n << " pesos em kg (inteiros separados por espaco ou Enter): ";
    for (int i = 0; i < n; i++) {
        cin >> pesos[i];
    }

    int total = insertionSort(pesos, n);

    cout << "Pesos em ordem crescente (kg): ";
    for (int i = 0; i < n; i++) {
        cout << pesos[i] << " ";
    }
    cout << endl << "Total de deslocamentos: " << total << endl;

    return 0;
}
