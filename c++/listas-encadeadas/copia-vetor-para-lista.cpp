/*
 * Cópia de vetor para lista — roteiro de leitura em Ohara
 * Robin quer acrescentar as páginas de um vetor ao fim de uma lista
 * encadeada. A lista de teste começa vazia.
 * Entrada: tamanho do vetor e números das páginas na ordem de leitura.
 * Saída: números das páginas na lista resultante.
 * Exemplo: 4  18 5 7 5 -> 18 5 7 5
 */
#include <iostream>
using namespace std;

struct No {
    int pagina;
    No* proximo;
};

No* copiarParaLista(No* inicio, int paginas[], int n) {
    No* fim = inicio;
    while (fim != nullptr && fim->proximo != nullptr)
        fim = fim->proximo;

    for (int i = 0; i < n; i++) {
        No* novo = new No{paginas[i], nullptr};
        if (inicio == nullptr) inicio = novo;
        else fim->proximo = novo;
        fim = novo;
    }
    return inicio;
}

int main() {
    int n;
    cout << "Quantidade de paginas no roteiro de Robin: ";
    cin >> n;

    int* paginas = new int[n];
    cout << "Numeros das paginas na ordem de leitura: ";
    for (int i = 0; i < n; i++) cin >> paginas[i];

    No* inicio = copiarParaLista(nullptr, paginas, n);
    for (No* p = inicio; p != nullptr; p = p->proximo)
        cout << p->pagina << " ";
    cout << endl;

    while (inicio != nullptr) {
        No* removido = inicio;
        inicio = inicio->proximo;
        delete removido;
    }
    delete[] paginas;
    return 0;
}
