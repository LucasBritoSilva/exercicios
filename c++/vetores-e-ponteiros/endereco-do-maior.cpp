/*
 * Endereço do maior elemento de um vetor
 * ---------------------------------------------------------------------------
 * Contexto : Nami quer localizar o baú com mais moedas no inventário do
 *            Sunny. Se houver empate, vale o primeiro baú encontrado.
 * Objetivo : ler uma quantidade de números, guardá-los em um vetor e descobrir
 *            onde está o maior. A função maximo() devolve um PONTEIRO para o
 *            maior elemento, isto é, o endereço de memória em que ele está.
 * Entrada  : 1) a quantidade n de baús (de 1 a 100);
 *            2) a quantidade de moedas em cada baú, na ordem do inventário.
 * Saída    : o maior elemento, a posição dele no vetor (a contagem começa em 0)
 *            e o endereço de memória. O endereço exibido pode variar.
 * Exemplo  : Entrada:  3
 *                      40 90 20
 *            Saída:    Moedas no bau mais cheio: 90
 *                      Posicao no vetor: 1 (a contagem comeca em 0)
 *                      Endereco de memoria: 0x7ffc29f3c224
 */

#include <iostream>
using namespace std;

const int MAX_ELEMENTOS = 100;   // capacidade máxima do vetor

// Devolve o endereço do maior elemento de v[0..n-1]. Pré-condição: n >= 1.
int* maximo(int n, int v[]) {
    int* endereco = &v[0];              // começa supondo que o maior é o primeiro
    for (int i = 1; i < n; i++) {
        if (v[i] > *endereco) {         // achou um valor maior: guarda o endereço dele
            endereco = &v[i];
        }
    }
    return endereco;
}

int main() {
    int n, moedas[MAX_ELEMENTOS];

    cout << "Quantidade de baus (1 a " << MAX_ELEMENTOS << "): ";
    while (!(cin >> n) || n < 1 || n > MAX_ELEMENTOS) {
        cin.clear();                    // limpa o estado de erro (ex.: digitou letras)
        cin.ignore(1000, '\n');         // descarta o restante da linha
        cout << "Quantidade invalida. Digite um valor de 1 a " << MAX_ELEMENTOS << ": ";
    }

    cout << "Moedas em cada um dos " << n << " baus (inteiros separados por espaco ou Enter): ";
    for (int i = 0; i < n; i++) {
        cin >> moedas[i];
    }

    int* endereco = maximo(n, moedas);

    cout << "Moedas no bau mais cheio: " << *endereco << endl;
    cout << "Posicao no vetor: " << (endereco - moedas) << " (a contagem comeca em 0)" << endl;
    cout << "Endereco de memoria: " << endereco << endl;

    return 0;
}
