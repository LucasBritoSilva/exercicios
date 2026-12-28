/*
 * Somar os valores de uma lista duplamente encadeada
 * ---------------------------------------------------------------------------
 * Contexto : cada nó registra quantas caixas de suprimentos viajam em um
 *            vagão do Puffing Tom. A estação de Water 7 precisa saber o
 *            total de caixas antes de liberar a partida.
 * Objetivo : percorre todos os nós e acumula seus valores inteiros
 *            em uma variável long long, sem modificar a lista.
 * Entrada  : nenhuma entrada pelo teclado; o programa utiliza
 *            quatro inteiros fixos (4, 2, 8, 1).
 * Saída    : a carga por vagão, o total de caixas e a carga original
 *            preservada após a soma.
 * Exemplo  : Entrada:  (nenhuma; a lista é inicializada no código)
 *            Saída:    Caixas por vagao: 4 2 8 1
 *                      Total de caixas: 15
 *                      Carga apos a soma: 4 2 8 1
 */
#include <iostream>
using namespace std;

struct No {
    int caixas;
    No* anterior;
    No* proximo;
};

void inserirFim(No*& inicio, int caixas) {
    No* novo = new No{caixas, nullptr, nullptr};
    if (inicio == nullptr) {
        inicio = novo;
        return;
    }
    No* atual = inicio;
    while (atual->proximo != nullptr) atual = atual->proximo;
    atual->proximo = novo;
    novo->anterior = atual;
}

void mostrar(No* inicio) {
    for (No* atual = inicio; atual != nullptr; atual = atual->proximo)
        cout << atual->caixas << " ";
    cout << "\n";
}

void liberar(No*& inicio) {
    while (inicio != nullptr) {
        No* proximo = inicio->proximo;
        delete inicio;
        inicio = proximo;
    }
}

// Complexidade: O(n).
long long somarElementos(No* inicio) {
    long long soma = 0;
    for (No* atual = inicio; atual != nullptr; atual = atual->proximo)
        soma += atual->caixas;
    return soma;
}

int main() {
    No* inicio = nullptr;
    inserirFim(inicio, 4);
    inserirFim(inicio, 2);
    inserirFim(inicio, 8);
    inserirFim(inicio, 1);
    cout << "Caixas por vagao: "; mostrar(inicio);
    cout << "Total de caixas: " << somarElementos(inicio) << "\n";
    cout << "Carga apos a soma: "; mostrar(inicio);
    liberar(inicio);
    return 0;
}
