/*
 * Cadastro de marinheiros em Marineford
 * ---------------------------------------------------------------------------
 * Objetivo : guardar os dados dos marinheiros em um vetor de estruturas.
 *            Para cada um, calcular a contribuição ao fundo da Marinha e
 *            a situação em relação à reserva. As regras são fictícias.
 *            O limite de isenção é 5000 na unidade de entrada (5 milhões
 *            de berries). Acima disso há contribuição. Aos 65 anos o marinheiro
 *            entra na reserva. Antes disso, informe quantos anos faltam.
 * Entrada  : um menu (1 = incluir, 2 = listar, 3 = sair). Ao incluir, digite
 *            nome (pode ter espaços), matrícula (texto sem espaços), soldo
 *            em milhares de berries (use ponto nos decimais) e idade em anos.
 * Saída    : dados de cada marinheiro, contribuição e situação na carreira.
 * Exemplo  : 1 / Monkey D. Garp / MAR-017 / 3000 / 65 / 2 / 3
 *            Trecho da listagem com dados simulados
 *            Fundo da Marinha: Isento
 *            Situacao: Na reserva
 */

#include <iostream>
#include <string>
using namespace std;

const int MAX_MARINHEIROS = 100;          // capacidade do cadastro
const float LIMITE_ISENCAO = 5000.0f;     // limite de isenção em milhares de berries
const int IDADE_RESERVA = 65;               // idade para entrar na reserva

struct Marinheiro {
    string nome;
    string matricula;
    float soldo;
    int idade;
    string contribuicao;                      // "Isento" ou "Contribuinte"
    string reserva;                           // situação do marinheiro na carreira
};

// O soldo determina a contribuição ao fundo da Marinha.
string situacaoContribuicao(float soldo) {
    if (soldo <= LIMITE_ISENCAO) {
        return "Isento";
    }
    return "Contribuinte";
}

// Informa se o marinheiro está na reserva ou quantos anos faltam.
string situacaoReserva(int idade) {
    if (idade < IDADE_RESERVA) {
        int anos = IDADE_RESERVA - idade;
        if (anos == 1) {
            return "Falta 1 ano para entrar na reserva";
        }
        return "Faltam " + to_string(anos) + " anos para entrar na reserva";
    }
    return "Na reserva";
}

// Lê os dados de um marinheiro e guarda na posição pos do vetor.
void cadastrarMarinheiro(Marinheiro marinheiros[], int pos) {
    cout << "Nome do marinheiro: ";
    getline(cin >> ws, marinheiros[pos].nome);  // descarta o Enter da leitura anterior

    cout << "Matricula (sem espacos, ex.: MAR-017): ";
    cin >> marinheiros[pos].matricula;

    cout << "Soldo mensal em mil berries (use ponto, ex.: 3500.50): ";
    while (!(cin >> marinheiros[pos].soldo) || marinheiros[pos].soldo < 0) {
        cin.clear();                             // limpa o estado de erro (ex.: digitou letras)
        cin.ignore(1000, '\n');                  // descarta o restante da linha
        cout << "Valor invalido. Digite um soldo maior ou igual a 0: ";
    }

    cout << "Idade em anos: ";
    while (!(cin >> marinheiros[pos].idade) || marinheiros[pos].idade < 0) {
        cin.clear();
        cin.ignore(1000, '\n');
        cout << "Valor invalido. Digite uma idade maior ou igual a 0: ";
    }

    marinheiros[pos].contribuicao = situacaoContribuicao(marinheiros[pos].soldo);
    marinheiros[pos].reserva = situacaoReserva(marinheiros[pos].idade);
}

// Mostra os dados de todos os marinheiros cadastrados.
void listarMarinheiros(const Marinheiro marinheiros[], int total) {
    if (total == 0) {
        cout << "Nenhum marinheiro cadastrado ainda." << endl;
        return;
    }

    for (int i = 0; i < total; i++) {
        cout << endl;
        cout << "Nome: " << marinheiros[i].nome << endl;
        cout << "Matricula: " << marinheiros[i].matricula << endl;
        cout << "Soldo em mil berries: " << marinheiros[i].soldo << endl;
        cout << "Idade: " << marinheiros[i].idade << endl;
        cout << "Fundo da Marinha: " << marinheiros[i].contribuicao << endl;
        cout << "Situacao: " << marinheiros[i].reserva << endl;
    }
}

int main() {
    Marinheiro marinheiros[MAX_MARINHEIROS];
    int totalMarinheiros = 0;
    int opcao;

    do {
        cout << endl;
        cout << "========== MARINHA DE MARINEFORD ==========" << endl;
        cout << "1 - Incluir marinheiro" << endl;
        cout << "2 - Listar marinheiros" << endl;
        cout << "3 - Sair" << endl;
        cout << "Escolha uma opcao (1 a 3): ";
        while (!(cin >> opcao) || opcao < 1 || opcao > 3) {
            cin.clear();
            cin.ignore(1000, '\n');
            cout << "Opcao invalida. Digite 1, 2 ou 3: ";
        }

        if (opcao == 1) {
            if (totalMarinheiros == MAX_MARINHEIROS) {
                cout << "O cadastro esta cheio (" << MAX_MARINHEIROS << " marinheiros)." << endl;
            } else {
                cadastrarMarinheiro(marinheiros, totalMarinheiros);
                totalMarinheiros++;
                cout << "Marinheiro cadastrado!" << endl;
            }
        } else if (opcao == 2) {
            listarMarinheiros(marinheiros, totalMarinheiros);
        }
    } while (opcao != 3);

    return 0;
}
