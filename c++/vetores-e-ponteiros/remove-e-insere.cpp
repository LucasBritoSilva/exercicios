/*
 * Inserção e remoção de elementos em um vetor (iterativa e recursiva)
 * ---------------------------------------------------------------------------
 * Contexto : Nami revisa as escalas do Thousand Sunny na Grand Line.
 *            O vetor guarda os códigos das ilhas na ordem da viagem.
 *            A posição de uma escala e o código da ilha são dados distintos.
 * Objetivo : inserir e remover elementos em uma posição qualquer de um vetor,
 *            deslocando os demais elementos. Cada operação existe em duas
 *            versões: com laço (remover, inserir) e recursiva (remover_recursivo,
 *            inserir_recursivo). Todas devolvem o NOVO tamanho do vetor.
 * Entrada  : 1) a quantidade inicial de escalas (de 1 a 100);
 *            2) os códigos das ilhas, separados por espaço ou Enter;
 *            3) em seguida, uma opção do menu (0 a 5) e os dados que ela pedir
 *               (posição e, na inserção, código da ilha). A contagem começa em 0.
 * Saída    : o roteiro atualizado após cada operação.
 * Exemplo  : Entrada:  5
 *                      10 20 30 40 50
 *                      3        (opção de inserção recursiva)
 *                      2        (posição)
 *                      99       (código da ilha)
 *                      0        (sair)
 *            Saída:    Escala inserida usando recursao!
 *                      Rota: 10 20 99 30 40 50
 */

#include <iostream>
using namespace std;

const int MAX_ELEMENTOS = 100;   // capacidade máxima do vetor

// Remove o elemento da posição k, deslocando os seguintes uma casa para a
// esquerda (versão com laço). Devolve o novo tamanho do vetor.
int remover(int n, int v[], int k) {
    for (; k < n - 1; k++) {
        v[k] = v[k + 1];
    }
    return n - 1;
}

// Mesma operação de remover(), em versão recursiva.
int remover_recursivo(int n, int v[], int k) {
    if (k >= n - 1) {                   // chegou ao último elemento: nada mais a deslocar
        return n - 1;
    }
    v[k] = v[k + 1];                    // traz o próximo elemento para a posição k
    return remover_recursivo(n, v, k + 1);
}

// Insere o valor y na posição k, deslocando os elementos de k em diante uma
// casa para a direita (versão com laço). Devolve o novo tamanho do vetor.
int inserir(int n, int v[], int k, int y) {
    for (int i = n; i > k; i--) {
        v[i] = v[i - 1];
    }
    v[k] = y;
    return n + 1;
}

// Mesma operação de inserir(), em versão recursiva.
// A cada chamada, um elemento é empurrado para a direita e n diminui até chegar a k.
int inserir_recursivo(int n, int v[], int k, int x) {
    if (n == k) {                       // chegou à posição de inserção
        v[k] = x;
        return n + 1;
    }
    v[n] = v[n - 1];                    // desloca o elemento anterior uma casa para a direita
    return 1 + inserir_recursivo(n - 1, v, k, x);   // cada nível soma 1: no fim, o total é o tamanho original + 1
}

// Mostra os n elementos do vetor em uma linha.
void mostrarVetor(const int v[], int n) {
    cout << "Rota: ";
    if (n == 0) {
        cout << "(vazia)";
    }
    for (int i = 0; i < n; i++) {
        cout << v[i] << " ";
    }
    cout << endl;
}

// Pergunta até o usuário digitar um inteiro entre minimo e maximo (inclusive).
int lerInteiro(const char* descricao, int minimo, int maximo) {
    int valor;
    cout << descricao << " (" << minimo << " a " << maximo << "): ";
    while (!(cin >> valor) || valor < minimo || valor > maximo) {
        cin.clear();                    // limpa o estado de erro (ex.: digitou letras)
        cin.ignore(1000, '\n');         // descarta o restante da linha
        cout << "Valor invalido. Digite um numero de " << minimo << " a " << maximo << ": ";
    }
    return valor;
}

int main() {
    int rota[MAX_ELEMENTOS];
    int n = lerInteiro("Quantidade inicial de escalas", 1, MAX_ELEMENTOS);

    cout << "Digite os " << n << " codigos das ilhas (separados por espaco ou Enter): ";
    for (int i = 0; i < n; i++) {
        cin >> rota[i];
    }
    cout << "Lembrete: as posicoes comecam em 0 (a primeira escala esta na posicao 0)." << endl;

    int opcao;
    do {
        cout << endl;
        cout << "========== ROTA DO SUNNY ==========" << endl;
        cout << "1 - Inserir escala" << endl;
        cout << "2 - Remover escala" << endl;
        cout << "3 - Inserir escala (recursivo)" << endl;
        cout << "4 - Remover escala (recursivo)" << endl;
        cout << "5 - Mostrar rota" << endl;
        cout << "0 - Sair" << endl;
        opcao = lerInteiro("Escolha uma opcao", 0, 5);

        if (opcao == 1 || opcao == 3) {                 // inserir
            if (n == MAX_ELEMENTOS) {
                cout << "A rota esta cheia (" << MAX_ELEMENTOS << " escalas)." << endl;
            } else {
                int posicao = lerInteiro("Posicao onde deseja inserir", 0, n);
                int codigoIlha;
                cout << "Codigo da ilha a inserir: ";
                cin >> codigoIlha;

                if (opcao == 1) {
                    n = inserir(n, rota, posicao, codigoIlha);
                    cout << "Escala inserida!" << endl;
                } else {
                    n = inserir_recursivo(n, rota, posicao, codigoIlha);
                    cout << "Escala inserida usando recursao!" << endl;
                }
                mostrarVetor(rota, n);
            }
        } else if (opcao == 2 || opcao == 4) {          // remover
            if (n == 0) {
                cout << "A rota esta vazia. Nao ha escala para remover." << endl;
            } else {
                int posicao = lerInteiro("Posicao da escala que deseja remover", 0, n - 1);

                if (opcao == 2) {
                    n = remover(n, rota, posicao);
                    cout << "Escala removida!" << endl;
                } else {
                    n = remover_recursivo(n, rota, posicao);
                    cout << "Escala removida usando recursao!" << endl;
                }
                mostrarVetor(rota, n);
            }
        } else if (opcao == 5) {
            mostrarVetor(rota, n);
        }
    } while (opcao != 0);

    cout << "Programa encerrado." << endl;

    return 0;
}
