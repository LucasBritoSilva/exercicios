/*
 * Remover todos os nós de uma lista duplamente encadeada
 * ---------------------------------------------------------------------------
 * Contexto : ao fim da viagem do Puffing Tom, a estação de Water 7 descarta
 *            a lista de vagões. Libere cada nó da composição.
 * Objetivo : apaga cada nó da lista e deixa o ponteiro inicial nulo,
 *            liberando a memória dos quatro elementos de demonstração.
 * Entrada  : nenhuma entrada pelo teclado; o programa cria uma lista
 *            de quatro inteiros (4, 2, 8, 1) diretamente no código.
 * Saída    : a composição inicial e a lista vazia após a viagem.
 * Exemplo  : Entrada:  (nenhuma; a lista é inicializada no código)
 *            Saída:    Vagoes do Puffing Tom: 4 2 8 1
 *                      Lista apos a viagem:
 */
#include <iostream>
using namespace std;

struct No {
    int numeroVagao;
    No* anterior;
    No* proximo;
};

void inserirFim(No*& inicio, int numeroVagao) {
    No* novo = new No{numeroVagao, nullptr, nullptr};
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
        cout << atual->numeroVagao << " ";
    cout << "\n";
}

void liberar(No*& inicio) {
    while (inicio != nullptr) {
        No* proximo = inicio->proximo;
        delete inicio;
        inicio = proximo;
    }
}

// Complexidade: O(n), pois cada nó é removido uma vez.
void removerTodos(No*& inicio) {
    liberar(inicio);
}

int main() {
    No* inicio = nullptr;
    inserirFim(inicio, 4);
    inserirFim(inicio, 2);
    inserirFim(inicio, 8);
    inserirFim(inicio, 1);
    cout << "Vagoes do Puffing Tom: "; mostrar(inicio);
    removerTodos(inicio);
    cout << "Lista apos a viagem: "; mostrar(inicio);
    liberar(inicio);
    return 0;
}
