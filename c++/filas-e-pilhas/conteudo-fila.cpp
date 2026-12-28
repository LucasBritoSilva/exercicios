/*
 * Fila de pedidos do Baratie
 * ---------------------------------------------------------------------------
 * Contexto : Sanji serve os pedidos na ordem em que chegaram à cozinha.
 *            Cada inteiro identifica uma comanda. Nem o Luffy fura a fila.
 * Objetivo : simular, com uma fila encadeada inicialmente vazia, a sequência
 *            enfileira(5), enfileira(3), desenfileira(), enfileira(2),
 *            enfileira(8), desenfileira(), desenfileira(), enfileira(9),
 *            enfileira(1), desenfileira(), enfileira(7), enfileira(6),
 *            desenfileira(), desenfileira(), enfileira(4), desenfileira(),
 *            desenfileira() e mostrar a fila após cada passo. Também permite
 *            enfileirar e desenfileirar pedidos manualmente.
 * Entrada  : um menu (1 = executar a sequência do exercício, 2 = enfileirar,
 *            3 = desenfileirar, 4 = mostrar a fila, 5 = sair).
 * Saída    : o conteúdo da fila (do início para o fim) após cada operação.
 * Exemplo  : Opção 1 -> ... desenfileira() = 6  Pedidos (inicio -> fim): 4
 *                       Pedidos na fila: 4
 */
#include <iomanip>
#include <iostream>
#include <string>
using namespace std;

const int DESENFILEIRA = -1;   // na sequência do exercício, marca uma chamada a desenfileira()

struct No {
    int pedido;
    No* proximo;
};

struct Fila {
    No* inicio;
    No* fim;
};

void criarFilaVazia(Fila& fila) {
    fila.inicio = nullptr;
    fila.fim = nullptr;
}

bool filaVazia(const Fila& fila) {
    return fila.inicio == nullptr;
}

// Insere no fim. Complexidade: O(1).
void enfileira(Fila& fila, int pedido) {
    No* novo = new No{pedido, nullptr};
    if (filaVazia(fila)) fila.inicio = novo;
    else fila.fim->proximo = novo;
    fila.fim = novo;
}

// Remove o nó do início e devolve o número do pedido. Retorna false se a fila estiver vazia.
bool desenfileira(Fila& fila, int& pedido) {
    if (filaVazia(fila)) return false;
    No* removido = fila.inicio;
    pedido = removido->pedido;
    fila.inicio = removido->proximo;
    if (fila.inicio == nullptr) fila.fim = nullptr;
    delete removido;
    return true;
}

void mostrar(const Fila& fila) {
    cout << "Pedidos (inicio -> fim): ";
    if (filaVazia(fila)) cout << "vazia";
    for (No* atual = fila.inicio; atual != nullptr; atual = atual->proximo)
        cout << atual->pedido << " ";
    cout << endl;
}

void liberar(Fila& fila) {
    int pedido;
    while (desenfileira(fila, pedido)) {}
}

void executarSequencia(Fila& fila) {
    int sequencia[] = {5, 3, DESENFILEIRA, 2, 8, DESENFILEIRA, DESENFILEIRA, 9, 1, DESENFILEIRA,
                       7, 6, DESENFILEIRA, DESENFILEIRA, 4, DESENFILEIRA, DESENFILEIRA};
    int total = sizeof(sequencia) / sizeof(sequencia[0]);

    liberar(fila);                           // o exercício começa com a fila vazia
    for (int i = 0; i < total; i++) {
        string operacao;
        int pedido;
        if (sequencia[i] == DESENFILEIRA) {
            if (desenfileira(fila, pedido)) operacao = "desenfileira() = " + to_string(pedido);
            else operacao = "desenfileira() (vazia)";
        } else {
            enfileira(fila, sequencia[i]);
            operacao = "enfileira(" + to_string(sequencia[i]) + ")";
        }
        cout << left << setw(24) << operacao;
        mostrar(fila);
    }

    cout << "Pedidos na fila: ";
    if (filaVazia(fila)) cout << "vazia";
    for (No* atual = fila.inicio; atual != nullptr; atual = atual->proximo)
        cout << atual->pedido << " ";
    cout << endl;
}

int main() {
    Fila fila;
    int opcao, pedido;
    criarFilaVazia(fila);

    do {
        cout << endl;
        cout << "========== FILA DO BARATIE ==========" << endl;
        cout << "1 - Executar a sequencia do exercicio" << endl;
        cout << "2 - Enfileirar um pedido" << endl;
        cout << "3 - Desenfileirar" << endl;
        cout << "4 - Mostrar a fila" << endl;
        cout << "5 - Sair" << endl;
        cout << "Escolha uma opcao (1 a 5): ";
        while (!(cin >> opcao) || opcao < 1 || opcao > 5) {
            cin.clear();
            cin.ignore(1000, '\n');
            cout << "Opcao invalida. Digite um numero de 1 a 5: ";
        }

        if (opcao == 1) {
            executarSequencia(fila);
        } else if (opcao == 2) {
            cout << "Numero do pedido: ";
            while (!(cin >> pedido)) {
                cin.clear();
                cin.ignore(1000, '\n');
                cout << "Valor invalido. Digite um numero inteiro: ";
            }
            enfileira(fila, pedido);
            mostrar(fila);
        } else if (opcao == 3) {
            if (desenfileira(fila, pedido)) cout << "Pedido servido: " << pedido << endl;
            else cout << "A fila esta vazia." << endl;
            mostrar(fila);
        } else if (opcao == 4) {
            mostrar(fila);
        }
    } while (opcao != 5);

    liberar(fila);
    return 0;
}
