/*
 * Inversão de uma lista — viagem de volta do Polar Tang
 * Law registrou as escalas dos Piratas Heart na ida. Inverta os vínculos
 * entre os nós para ler o roteiro de volta, da última ilha até a primeira.
 * Entrada: quantidade de escalas e códigos das ilhas na ordem da ida.
 * Saída: códigos na ordem inversa.
 * Exemplo: 4  6 11 3 8 -> 8 3 11 6
 */
#include <iostream>
using namespace std;

struct No {
    int codigoIlha;
    No* proximo;
};

No* inverter(No* inicio) {
    No* anterior = nullptr;
    No* atual = inicio;

    while (atual != nullptr) {
        No* proximo = atual->proximo;
        atual->proximo = anterior;
        anterior = atual;
        atual = proximo;
    }
    return anterior;
}

int main() {
    int n, codigoIlha;
    No* rota = nullptr;
    No* fim = nullptr;

    cout << "Quantidade de escalas e codigos das ilhas na ida: ";
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> codigoIlha;
        No* novo = new No{codigoIlha, nullptr};
        if (rota == nullptr) rota = novo;
        else fim->proximo = novo;
        fim = novo;
    }

    rota = inverter(rota);
    for (No* p = rota; p != nullptr; p = p->proximo)
        cout << p->codigoIlha << " ";
    cout << endl;

    while (rota != nullptr) {
        No* removido = rota;
        rota = rota->proximo;
        delete removido;
    }
    return 0;
}
