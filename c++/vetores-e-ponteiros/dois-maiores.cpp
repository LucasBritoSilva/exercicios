/*
 * Dois maiores elementos de um vetor (retorno por ponteiros)
 * ---------------------------------------------------------------------------
 * Contexto : a Cross Guild recebeu cartazes de marinheiros e quer destacar
 *            as duas maiores recompensas. Cada cartaz conta uma vez, mesmo
 *            se houver empate. Os valores do exemplo são fictícios.
 * Objetivo : ler uma quantidade de números, guardá-los em um vetor e descobrir
 *            o maior e o segundo maior. A função dois_maiores() devolve os dois
 *            resultados por meio de ponteiros. Valores repetidos contam como
 *            elementos diferentes (em 9 9 3, o maior e o segundo maior são 9).
 * Entrada  : 1) a quantidade n de cartazes (de 2 a 100);
 *            2) os n valores inteiros em milhões de berries.
 * Saída    : as duas maiores recompensas em milhões de berries.
 * Exemplo  : Entrada:  4
 *                      30 90 70 50
 *            Saída:    Maior recompensa: 90
 *                      Segunda maior recompensa: 70
 */

#include <iostream>
using namespace std;

const int MAX_ELEMENTOS = 100;   // capacidade máxima do vetor

// Descobre o maior e o segundo maior de v[0..n-1] e os devolve pelos ponteiros.
// Pré-condição: n >= 2.
void dois_maiores(int n, int v[], int* maior, int* segundo) {
    // Começa com os dois primeiros elementos, já na ordem correta.
    if (v[0] >= v[1]) {
        *maior = v[0];
        *segundo = v[1];
    } else {
        *maior = v[1];
        *segundo = v[0];
    }

    for (int i = 2; i < n; i++) {
        if (v[i] > *maior) {            // novo maior: o antigo maior vira o segundo
            *segundo = *maior;
            *maior = v[i];
        } else if (v[i] > *segundo) {   // não é o maior, mas supera o segundo
            *segundo = v[i];
        }
    }
}

int main() {
    int n, recompensas[MAX_ELEMENTOS], maior, segundo;

    cout << "Quantidade de cartazes (2 a " << MAX_ELEMENTOS << "): ";
    while (!(cin >> n) || n < 2 || n > MAX_ELEMENTOS) {
        cin.clear();                    // limpa o estado de erro (ex.: digitou letras)
        cin.ignore(1000, '\n');         // descarta o restante da linha
        cout << "Quantidade invalida. Digite um valor de 2 a " << MAX_ELEMENTOS << ": ";
    }

    cout << "Digite as " << n << " recompensas em milhoes de berries: ";
    for (int i = 0; i < n; i++) {
        cin >> recompensas[i];
    }

    dois_maiores(n, recompensas, &maior, &segundo);   // passa os endereços dos dois resultados

    cout << "Maior recompensa: " << maior << endl;
    cout << "Segunda maior recompensa: " << segundo << endl;

    return 0;
}
