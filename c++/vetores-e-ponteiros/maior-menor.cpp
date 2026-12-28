/*
 * Maior e menor elemento de um vetor (retorno por ponteiros)
 * ---------------------------------------------------------------------------
 * Contexto : Chopper registrou as temperaturas ao longo de uma expedição
 *            na ilha de Drum. Há medições acima e abaixo de zero.
 * Objetivo : ler uma quantidade de números, guardá-los em um vetor e descobrir
 *            o maior e o menor. A função min_max() devolve os dois resultados
 *            por meio de ponteiros.
 * Entrada  : 1) a quantidade n de medições (de 1 a 100);
 *            2) as n temperaturas inteiras em °C, separadas por espaço ou Enter.
 * Saída    : a maior e a menor temperatura em °C.
 * Exemplo  : Entrada:  4
 *                      -3 9 -12 7
 *            Saída:    Temperatura maxima (C): 9
 *                      Temperatura minima (C): -12
 */

#include <iostream>
using namespace std;

const int MAX_ELEMENTOS = 100;   // capacidade máxima do vetor

// Descobre o maior e o menor de v[0..n-1] e os devolve pelos ponteiros.
// Pré-condição: n >= 1.
void min_max(int n, int v[], int* maior, int* menor) {
    *maior = v[0];
    *menor = v[0];

    for (int i = 1; i < n; i++) {
        if (v[i] > *maior) {
            *maior = v[i];
        }
        if (v[i] < *menor) {
            *menor = v[i];
        }
    }
}

int main() {
    int n, temperaturas[MAX_ELEMENTOS], maior, menor;

    cout << "Quantidade de medicoes (1 a " << MAX_ELEMENTOS << "): ";
    while (!(cin >> n) || n < 1 || n > MAX_ELEMENTOS) {
        cin.clear();                    // limpa o estado de erro (ex.: digitou letras)
        cin.ignore(1000, '\n');         // descarta o restante da linha
        cout << "Quantidade invalida. Digite um valor de 1 a " << MAX_ELEMENTOS << ": ";
    }

    cout << "Digite as " << n << " temperaturas em graus Celsius (inteiros): ";
    for (int i = 0; i < n; i++) {
        cin >> temperaturas[i];
    }

    min_max(n, temperaturas, &maior, &menor);      // passa o endereço das variáveis que receberão o resultado

    cout << "Temperatura maxima (C): " << maior << endl;
    cout << "Temperatura minima (C): " << menor << endl;

    return 0;
}
