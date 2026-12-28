/*
 * Intercalação de listas ordenadas — cartazes do East Blue e do West Blue
 * A Marinha reúne os cartazes de dois mares. Intercale as recompensas em
 * ordem crescente, consumindo as listas de origem e reutilizando seus nós.
 * Entrada: para cada mar, quantidade de cartazes e recompensas já ordenadas
 *          em milhões de berries. Comece pelo East Blue.
 * Saída: uma lista ordenada com todas as recompensas, inclusive as repetidas.
 * Exemplo: 3  10 30 50   2  20 30 -> 10 20 30 30 50
 */
#include <iostream>
using namespace std;

struct No {
    int recompensa;
    No* proximo;
};

No* lerLista(int n) {
    No* inicio = nullptr;
    No* fim = nullptr;
    for (int i = 0, recompensa; i < n; i++) {
        cin >> recompensa;
        No* novo = new No{recompensa, nullptr};
        if (inicio == nullptr) inicio = novo;
        else fim->proximo = novo;
        fim = novo;
    }
    return inicio;
}

No* intercala(No* a, No* b) {
    No* inicio = nullptr;
    No* fim = nullptr;

    while (a != nullptr && b != nullptr) {
        No* escolhido;
        if (a->recompensa <= b->recompensa) {
            escolhido = a;
            a = a->proximo;
        } else {
            escolhido = b;
            b = b->proximo;
        }

        if (inicio == nullptr) inicio = escolhido;
        else fim->proximo = escolhido;
        fim = escolhido;
    }

    No* restante = (a != nullptr) ? a : b;
    if (inicio == nullptr) inicio = restante;
    else fim->proximo = restante;
    return inicio;
}

int main() {
    int n, m;
    cout << "East Blue - quantidade e recompensas em ordem crescente (milhoes): ";
    cin >> n;
    No* eastBlue = lerLista(n);

    cout << "West Blue - quantidade e recompensas em ordem crescente (milhoes): ";
    cin >> m;
    No* westBlue = lerLista(m);

    No* resultado = intercala(eastBlue, westBlue);
    for (No* p = resultado; p != nullptr; p = p->proximo)
        cout << p->recompensa << " ";
    cout << endl;

    while (resultado != nullptr) {
        No* removido = resultado;
        resultado = resultado->proximo;
        delete removido;
    }
    return 0;
}
