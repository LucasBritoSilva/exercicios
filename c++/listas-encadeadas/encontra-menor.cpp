/*
 * Menor elemento de uma lista — rotas para Alabasta
 * Vivi compara as distâncias de rotas até Alabasta. A função devolve um
 * ponteiro para o nó com a menor distância ou nullptr se a lista estiver vazia.
 * Entrada: quantidade de rotas e distâncias inteiras em milhas náuticas.
 * Saída: menor distância ou a mensagem "Lista vazia."
 * Exemplo: 4  84 53 72 53 -> Menor distancia (milhas nauticas): 53
 */
#include <iostream>
using namespace std;

struct No {
    int distancia;
    No* proximo;
};

No* encontraMenor(No* inicio) {
    if (inicio == nullptr) return nullptr;

    No* menor = inicio;
    for (No* atual = inicio->proximo; atual != nullptr; atual = atual->proximo)
        if (atual->distancia < menor->distancia) menor = atual;

    return menor;
}

int main() {
    int n, distancia;
    No* inicio = nullptr;
    No* fim = nullptr;

    cout << "Quantidade de rotas e distancias em milhas nauticas: ";
    cin >> n;

    for (int i = 0; i < n; i++) {
        cin >> distancia;
        No* novo = new No{distancia, nullptr};
        if (inicio == nullptr) inicio = novo;
        else fim->proximo = novo;
        fim = novo;
    }

    No* menor = encontraMenor(inicio);
    if (menor == nullptr) cout << "Lista vazia." << endl;
    else cout << "Menor distancia (milhas nauticas): " << menor->distancia << endl;

    while (inicio != nullptr) {
        No* removido = inicio;
        inicio = inicio->proximo;
        delete removido;
    }
    return 0;
}
