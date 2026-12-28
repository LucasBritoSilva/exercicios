/*
 * Criar uma cópia independente de uma lista duplamente encadeada
 * ---------------------------------------------------------------------------
 * Contexto : a estação de Water 7 envia a Enies Lobby uma cópia da lista de
 *            vagões do Puffing Tom. Cada estação deve ter sua própria lista.
 * Objetivo : cria novos nós com os mesmos valores, preservando a
 *            ordem e os vínculos sem reutilizar nós da origem.
 * Entrada  : nenhuma entrada pelo teclado; o programa monta uma
 *            lista com quatro inteiros fixos (4, 2, 8, 1).
 * Saída    : a lista original, a cópia e, após liberar a cópia, a lista
 *            original intacta.
 * Exemplo  : Entrada:  (nenhuma; a lista é inicializada no código)
 *            Saída:    Lista de Water 7: 4 2 8 1
 *                      Copia de Enies Lobby: 4 2 8 1
 *                      Original apos liberar a copia: 4 2 8 1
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

// Complexidade: O(n), criando nós independentes.
No* copiarLista(No* inicio) {
    No* copia = nullptr;
    No* ultimo = nullptr;
    for (No* atual = inicio; atual != nullptr; atual = atual->proximo) {
        No* novo = new No{atual->numeroVagao, ultimo, nullptr};
        if (ultimo != nullptr) ultimo->proximo = novo;
        else copia = novo;
        ultimo = novo;
    }
    return copia;
}

int main() {
    No* inicio = nullptr;
    inserirFim(inicio, 4);
    inserirFim(inicio, 2);
    inserirFim(inicio, 8);
    inserirFim(inicio, 1);
    cout << "Lista de Water 7: "; mostrar(inicio);
    No* copia = copiarLista(inicio); cout << "Copia de Enies Lobby: "; mostrar(copia); liberar(copia);
    cout << "Original apos liberar a copia: "; mostrar(inicio);
    liberar(inicio);
    return 0;
}
