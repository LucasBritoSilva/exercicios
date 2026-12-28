/*
 * Bubble Sort com flag — vendas do Baratie
 * ---------------------------------------------------------------------------
 * Enunciado: Zeff anotou os pratos vendidos por seis garçons do Baratie no
 *            almoço. Ordene as quantidades [4, 3, 1, 5, 6, 7] em ordem crescente
 *            usando o Bubble Sort com flag (parada antecipada).
 * Entrada  : nenhuma (o vetor de vendas está fixo no código).
 * Saída    : o vetor de vendas antes e depois da ordenação.
 * Exemplo  : Pratos vendidos no Baratie: 4 3 1 5 6 7
 *            Vendas em ordem crescente: 1 3 4 5 6 7
 */

#include <iostream>
using namespace std;

// Troca o conteúdo de duas variáveis inteiras (recebe o endereço de cada uma).
void troca(int* a, int* b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

// Ordena a[0..n-1] em ordem crescente.
// A "flag" trocou indica se houve troca na passagem; se não houve, para antes.
void bubble_sort(int a[], int n) {
    for (int i = 0; i < n - 1; i++) {
        bool trocou = false;
        for (int j = 0; j < n - 1 - i; j++) {
            if (a[j] > a[j + 1]) {
                troca(&a[j], &a[j + 1]);
                trocou = true;
            }
        }
        if (!trocou) {          // nenhuma troca: já está ordenado
            break;
        }
    }
}

// Mostra os n elementos do vetor em uma linha.
void imprimir(int a[], int n) {
    for (int i = 0; i < n; i++) {
        cout << a[i] << " ";
    }
    cout << endl;
}

int main() {
    int pratosVendidos[] = {4, 3, 1, 5, 6, 7};   // pratos vendidos por garçom
    int n = 6;

    cout << "Pratos vendidos no Baratie: ";
    imprimir(pratosVendidos, n);

    bubble_sort(pratosVendidos, n);

    cout << "Vendas em ordem crescente: ";
    imprimir(pratosVendidos, n);

    return 0;
}
