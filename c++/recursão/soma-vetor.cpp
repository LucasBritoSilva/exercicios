/*
 * Soma dos elementos de um vetor — recursiva
 * ---------------------------------------------------------------------------
 * Contexto : Jinbe anotou a distância de cada trecho de uma expedição do
 *            Thousand Sunny. O diário precisa do total em milhas náuticas.
 * Objetivo : somar os n primeiros elementos de um vetor de números reais.
 *            A soma de n elementos é o último elemento mais a soma dos n-1
 *            primeiros; com um só elemento, a soma é ele mesmo.
 * Entrada  : 1) a quantidade n de trechos (de 1 a 100);
 *            2) as n distâncias reais (use ponto nos decimais, como em 2.5),
 *               separadas por espaço ou Enter.
 * Saída    : a distância total em milhas náuticas.
 * Exemplo  : Entrada:  3
 *                      12.5 7.5 3
 *            Saída:    Distancia total em milhas nauticas: 23
 */

#include <iostream>
using namespace std;

const int MAX_ELEMENTOS = 100;   // capacidade máxima do vetor

// Devolve a soma de v[0..n-1]. Pré-condição: n >= 1.
float soma(float v[], int n) {
    if (n == 1) {                       // caso base: um só elemento
        return v[0];
    }
    float s = v[n - 1];                 // último elemento
    return s + soma(v, n - 1);          // + soma dos n-1 primeiros
}

int main() {
    float distancias[MAX_ELEMENTOS];
    int n;

    cout << "Quantos trechos tem a viagem (1 a " << MAX_ELEMENTOS << ")? ";
    while (!(cin >> n) || n < 1 || n > MAX_ELEMENTOS) {
        cin.clear();                    // limpa o estado de erro (ex.: digitou letras)
        cin.ignore(1000, '\n');         // descarta o restante da linha
        cout << "Valor invalido. Digite uma quantidade de 1 a " << MAX_ELEMENTOS << ": ";
    }

    cout << "Digite as " << n << " distancias em milhas nauticas (use ponto nos decimais): ";
    for (int i = 0; i < n; i++) {
        cin >> distancias[i];
    }

    cout << "Distancia total em milhas nauticas: " << soma(distancias, n) << endl;

    return 0;
}
