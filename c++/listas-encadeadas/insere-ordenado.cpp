/*
 * Inserção ordenada — mural de procurados da Marinha
 * Insira cada recompensa na lista em ordem crescente, inclusive a do novo
 * cartaz. Piratas diferentes podem ter recompensas iguais.
 * Entrada: quantidade inicial de cartazes, valores em qualquer ordem e
 *          valor do novo cartaz. Use milhões de berries para os valores.
 * Saída: recompensas ordenadas após a última inserção.
 * Exemplo: 4  50 10 30 80  30 -> 10 30 30 50 80
 */
#include <iostream>
using namespace std;

struct No {
    int recompensa;
    No* proximo;
};

No* inserir(No* inicio, int recompensa) {
    No* novo = new No{recompensa, nullptr};
    if (inicio == nullptr || recompensa <= inicio->recompensa) {
        novo->proximo = inicio;
        return novo;
    }

    No* atual = inicio;
    while (atual->proximo != nullptr && atual->proximo->recompensa < recompensa)
        atual = atual->proximo;

    novo->proximo = atual->proximo;
    atual->proximo = novo;
    return inicio;
}

int main() {
    int n, recompensa;
    No* inicio = nullptr;

    cout << "Quantidade inicial de cartazes: ";
    cin >> n;
    cout << "Recompensas em milhoes de berries: ";
    for (int i = 0; i < n; i++) {
        cin >> recompensa;
        inicio = inserir(inicio, recompensa);
    }

    cout << "Recompensa do novo cartaz em milhoes: ";
    cin >> recompensa;
    inicio = inserir(inicio, recompensa);

    for (No* p = inicio; p != nullptr; p = p->proximo)
        cout << p->recompensa << " ";
    cout << endl;

    while (inicio != nullptr) {
        No* removido = inicio;
        inicio = inicio->proximo;
        delete removido;
    }
    return 0;
}
