/*
 * Bubble Sort com contagem de trocas
 * ---------------------------------------------------------------------------
 * Contexto : no cais de Water 7, Franky quer ordenar as caixas por peso.
 *            Conte cada troca de vizinhos durante a ordenação.
 * Objetivo : ordenar números inteiros em ordem CRESCENTE com o Bubble Sort
 *            (com parada antecipada) e contar quantas trocas foram feitas.
 * Entrada  : 1) a quantidade n de caixas (de 1 a 100);
 *            2) os n pesos inteiros em kg, separados por espaço ou Enter.
 * Saída    : o vetor ordenado e o total de trocas realizadas.
 * Exemplo  : Entrada:  5
 *                      50 40 30 20 10
 *            Saída:    Pesos em ordem crescente (kg): 10 20 30 40 50
 *                      Trocas: 10
 */

#include <iostream>
using namespace std;

const int MAX_ELEMENTOS = 100;   // capacidade máxima do vetor

// Ordena v[0..n-1] em ordem crescente e devolve quantas trocas foram feitas.
int bubbleSort(int v[], int n) {
    int trocas = 0;

    for (int i = 0; i < n - 1; i++) {              // cada passagem leva o maior valor restante para o fim
        bool houveTroca = false;                    // nesta passagem ainda não houve troca

        for (int j = 0; j < n - 1 - i; j++) {       // compara pares vizinhos
            if (v[j] > v[j + 1]) {                  // par fora de ordem: troca
                int temp = v[j];
                v[j] = v[j + 1];
                v[j + 1] = temp;

                houveTroca = true;
                trocas++;
            }
        }

        if (!houveTroca) {                          // passagem sem trocas: o vetor já está ordenado
            break;
        }
    }

    return trocas;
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

    int totalTrocas = bubbleSort(pesos, n);

    cout << "Pesos em ordem crescente (kg): ";
    for (int i = 0; i < n; i++) {
        cout << pesos[i] << " ";
    }
    cout << endl << "Trocas: " << totalTrocas << endl;

    return 0;
}
