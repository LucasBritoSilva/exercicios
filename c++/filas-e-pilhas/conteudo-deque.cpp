/*
 * Deque de caixotes no porão do Thousand Sunny
 * ---------------------------------------------------------------------------
 * Contexto : Franky organiza os caixotes numerados do Thousand Sunny em uma
 *            fileira. A proa corresponde ao começo do deque e a popa, ao fim.
 *            É possível carregar e descarregar pelas duas extremidades.
 * Objetivo : simular, com um deque duplamente encadeado inicialmente vazio, a
 *            sequência insereComeco(3), insereFim(8), insereFim(9),
 *            insereComeco(5), removeComeco(), removeFim(), insereComeco(6),
 *            insereFim(7), removeComeco(), removeFim(), removeFim() e mostrar
 *            o deque após cada passo. Também permite fazer as operações
 *            manualmente.
 * Entrada  : um menu (1 = executar a sequência do exercício, 2 = inserir no
 *            começo, 3 = inserir no fim, 4 = remover do começo, 5 = remover do
 *            fim, 6 = mostrar o deque, 7 = sair).
 * Saída    : o conteúdo do deque (da proa para a popa) após cada operação.
 * Exemplo  : Opção 1 -> ... removeFim() = 8  Deque (proa -> popa): 3
 *                       Caixotes restantes: 3
 */
#include <iomanip>
#include <iostream>
#include <string>
using namespace std;

// Tipos de operação usados na sequência do exercício.
const int INSERE_COMECO = 1;
const int INSERE_FIM = 2;
const int REMOVE_COMECO = 3;
const int REMOVE_FIM = 4;

struct No {
    int codigo;
    No* anterior;
    No* proximo;
};

struct Deque {
    No* inicio;
    No* fim;
};

struct Operacao {
    int tipo;
    int codigo;     // usado apenas nas inserções
};

void criarDequeVazio(Deque& deque) {
    deque.inicio = nullptr;
    deque.fim = nullptr;
}

bool dequeVazio(const Deque& deque) {
    return deque.inicio == nullptr;
}

// Complexidade das quatro operações: O(1).
void insereComeco(Deque& deque, int codigo) {
    No* novo = new No{codigo, nullptr, deque.inicio};
    if (dequeVazio(deque)) deque.fim = novo;
    else deque.inicio->anterior = novo;
    deque.inicio = novo;
}

void insereFim(Deque& deque, int codigo) {
    No* novo = new No{codigo, deque.fim, nullptr};
    if (dequeVazio(deque)) deque.inicio = novo;
    else deque.fim->proximo = novo;
    deque.fim = novo;
}

bool removeComeco(Deque& deque, int& codigo) {
    if (dequeVazio(deque)) return false;
    No* removido = deque.inicio;
    codigo = removido->codigo;
    deque.inicio = removido->proximo;
    if (deque.inicio == nullptr) deque.fim = nullptr;
    else deque.inicio->anterior = nullptr;
    delete removido;
    return true;
}

bool removeFim(Deque& deque, int& codigo) {
    if (dequeVazio(deque)) return false;
    No* removido = deque.fim;
    codigo = removido->codigo;
    deque.fim = removido->anterior;
    if (deque.fim == nullptr) deque.inicio = nullptr;
    else deque.fim->proximo = nullptr;
    delete removido;
    return true;
}

void mostrar(const Deque& deque) {
    cout << "Deque (proa -> popa): ";
    if (dequeVazio(deque)) cout << "vazio";
    for (No* atual = deque.inicio; atual != nullptr; atual = atual->proximo)
        cout << atual->codigo << " ";
    cout << endl;
}

void liberar(Deque& deque) {
    int codigo;
    while (removeComeco(deque, codigo)) {}
}

void executarSequencia(Deque& deque) {
    Operacao sequencia[] = {
        {INSERE_COMECO, 3}, {INSERE_FIM, 8}, {INSERE_FIM, 9}, {INSERE_COMECO, 5},
        {REMOVE_COMECO, 0}, {REMOVE_FIM, 0}, {INSERE_COMECO, 6}, {INSERE_FIM, 7},
        {REMOVE_COMECO, 0}, {REMOVE_FIM, 0}, {REMOVE_FIM, 0}
    };
    int total = sizeof(sequencia) / sizeof(sequencia[0]);

    liberar(deque);                          // o exercício começa com o deque vazio
    for (int i = 0; i < total; i++) {
        string operacao;
        int codigo;
        if (sequencia[i].tipo == INSERE_COMECO) {
            insereComeco(deque, sequencia[i].codigo);
            operacao = "insereComeco(" + to_string(sequencia[i].codigo) + ")";
        } else if (sequencia[i].tipo == INSERE_FIM) {
            insereFim(deque, sequencia[i].codigo);
            operacao = "insereFim(" + to_string(sequencia[i].codigo) + ")";
        } else if (sequencia[i].tipo == REMOVE_COMECO) {
            if (removeComeco(deque, codigo)) operacao = "removeComeco() = " + to_string(codigo);
            else operacao = "removeComeco() (vazio)";
        } else {
            if (removeFim(deque, codigo)) operacao = "removeFim() = " + to_string(codigo);
            else operacao = "removeFim() (vazio)";
        }
        cout << left << setw(22) << operacao;
        mostrar(deque);
    }

    cout << "Caixotes restantes: ";
    if (dequeVazio(deque)) cout << "vazio";
    for (No* atual = deque.inicio; atual != nullptr; atual = atual->proximo)
        cout << atual->codigo << " ";
    cout << endl;
}

int lerCodigo() {
    int codigo;
    cout << "Codigo do caixote: ";
    while (!(cin >> codigo)) {
        cin.clear();
        cin.ignore(1000, '\n');
        cout << "Valor invalido. Digite um numero inteiro: ";
    }
    return codigo;
}

int main() {
    Deque deque;
    int opcao, codigo;
    criarDequeVazio(deque);

    do {
        cout << endl;
        cout << "========== DEQUE DO SUNNY ==========" << endl;
        cout << "1 - Executar a sequencia do exercicio" << endl;
        cout << "2 - Inserir caixote na proa" << endl;
        cout << "3 - Inserir caixote na popa" << endl;
        cout << "4 - Remover da proa" << endl;
        cout << "5 - Remover da popa" << endl;
        cout << "6 - Mostrar o deque" << endl;
        cout << "7 - Sair" << endl;
        cout << "Escolha uma opcao (1 a 7): ";
        while (!(cin >> opcao) || opcao < 1 || opcao > 7) {
            cin.clear();
            cin.ignore(1000, '\n');
            cout << "Opcao invalida. Digite um numero de 1 a 7: ";
        }

        if (opcao == 1) {
            executarSequencia(deque);
        } else if (opcao == 2) {
            insereComeco(deque, lerCodigo());
            mostrar(deque);
        } else if (opcao == 3) {
            insereFim(deque, lerCodigo());
            mostrar(deque);
        } else if (opcao == 4 || opcao == 5) {
            bool removeu;
            if (opcao == 4) removeu = removeComeco(deque, codigo);
            else removeu = removeFim(deque, codigo);
            if (removeu) cout << "Caixote removido: " << codigo << endl;
            else cout << "O deque esta vazio." << endl;
            mostrar(deque);
        } else if (opcao == 6) {
            mostrar(deque);
        }
    } while (opcao != 7);

    liberar(deque);
    return 0;
}
