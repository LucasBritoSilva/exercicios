/*
 * Rotação de uma lista — vigia no Thousand Sunny
 * Ao fim do turno, o primeiro vigia dos Chapéus de Palha passa para o fim
 * da escala. Mova o primeiro nó da lista para o final.
 * Entrada: quantidade de vigias e códigos dos tripulantes na ordem dos turnos.
 * Saída: escala após uma rotação à esquerda.
 * Exemplo: 4  3 1 7 2 -> 1 7 2 3
 */
#include <iostream>
using namespace std;

struct No {
    int codigoVigia;
    No* proximo;
};

No* rotaciona(No* inicio) {
    if (inicio == nullptr || inicio->proximo == nullptr) return inicio;

    No* primeiro = inicio;
    No* fim = inicio;
    while (fim->proximo != nullptr) fim = fim->proximo;

    inicio = inicio->proximo;
    fim->proximo = primeiro;
    primeiro->proximo = nullptr;
    return inicio;
}

int main() {
    int n, codigoVigia;
    No* escala = nullptr;
    No* fim = nullptr;

    cout << "Quantidade de vigias e codigos na ordem dos turnos: ";
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> codigoVigia;
        No* novo = new No{codigoVigia, nullptr};
        if (escala == nullptr) escala = novo;
        else fim->proximo = novo;
        fim = novo;
    }

    escala = rotaciona(escala);
    for (No* p = escala; p != nullptr; p = p->proximo)
        cout << p->codigoVigia << " ";
    cout << endl;

    while (escala != nullptr) {
        No* removido = escala;
        escala = escala->proximo;
        delete removido;
    }
    return 0;
}
