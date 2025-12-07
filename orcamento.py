import json  # Importa o módulo para salvar e carregar dados

# --- VARIÁVEIS GLOBAIS ---
# Lista global que armazenará todos os dicionários de transações
transacoes = []
saldo_total = 0.0
# Nome do arquivo onde as transações serão salvas
NOME_ARQUIVO = "transacoes.json"


# --- FUNÇÕES DE PERSISTÊNCIA (Salvar/Carregar) ---

def carregar_transacoes():
    """Carrega as transações do arquivo JSON, se ele existir."""
    global transacoes
    try:
        # Abre o arquivo no modo leitura ('r')
        with open(NOME_ARQUIVO, 'r') as arquivo:
            # Carrega o conteúdo JSON para a lista 'transacoes'
            transacoes = json.load(arquivo)
            print(f"\n[INFO] Dados carregados do arquivo {NOME_ARQUIVO}.")
    except FileNotFoundError:
        print("\n[INFO] Arquivo de transações não encontrado. Iniciando com lista vazia.")
    except json.JSONDecodeError:
        print("\n[ERRO] O arquivo de transações está corrompido. Iniciando com lista vazia.")
        transacoes = []  # Garante que a lista não fique travada


def salvar_transacoes():
    """Salva a lista de transações atual no arquivo JSON."""
    global transacoes
    try:
        # Abre o arquivo no modo escrita ('w')
        with open(NOME_ARQUIVO, 'w') as arquivo:
            # Salva o conteúdo da lista 'transacoes' no formato JSON
            # indent=4 formata o arquivo para que seja legível
            json.dump(transacoes, arquivo, indent=4)
        print(f"\n[INFO] Todas as transações salvas com sucesso em {NOME_ARQUIVO}.")
    except Exception as e:
        print(f"\n[ERRO] Não foi possível salvar as transações: {e}")


# --- FUNÇÕES DE TRANSAÇÃO ---

def adicionar_transacao():
    # ⚠️ CORREÇÃO: Garante que estamos usando a lista global
    global transacoes

    print("\n" + "=" * 30)
    print("      ADICIONAR TRANSAÇÃO")
    print("=" * 30)

    # 1. Pergunta o tipo de transação (Entrada/Saída)
    tipo = input("Digite o tipo (R para Receita ou D para Despesa): ").upper()

    # Validação básica
    if tipo not in ('R', 'D'):
        print("\n[ERRO] Tipo inválido. Use R ou D.")
        return  # Sai da função

    # 2. Pergunta o valor e trata a conversão
    try:
        valor = float(input("Digite o valor da transação: R$ "))
        if valor <= 0:
            print("\n[ERRO] O valor deve ser positivo.")
            return

    except ValueError:
        print("\n[ERRO] Valor inválido. Digite apenas números.")
        return

    # 3. Garante que a despesa seja armazenada como número negativo
    if tipo == 'D':
        valor *= -1  # Multiplica por -1 para ser negativo

    # 4. Adiciona a transação à lista (como um dicionário)
    transacoes.append({
        'tipo': 'Receita' if tipo == 'R' else 'Despesa',
        'valor': valor
    })

    # 5. Mensagem de confirmação
    print("\nTransação adicionada com sucesso!")
    print("-" * 30)


def calcular_saldo():
    """Calcula e exibe o saldo total das transações."""
    global saldo_total

    # Recalcula o saldo somando os valores da lista
    saldo_total = sum(t['valor'] for t in transacoes)

    # Exibe o resultado formatado com moeda (R$)
    print("\n" + "--- SALDO ATUAL ---")
    print(f"O saldo total é: R$ {saldo_total:.2f}")
    print("-------------------" + "\n")

    # Exibe a lista completa de transações para referência
    print("--- HISTÓRICO DE TRANSAÇÕES ---")
    if not transacoes:
        print("Nenhuma transação registrada.")
    else:
        for i, t in enumerate(transacoes, 1):
            # Determina o display baseado no sinal do valor
            tipo_display = "RECEITA" if t['valor'] > 0 else "DESPESA"
            valor_display = abs(t['valor'])  # Mostra o valor absoluto
            print(f"{i}. {tipo_display}: R$ {valor_display:.2f}")
    print("-" * 30)


# --- FUNÇÃO PRINCIPAL ---

def menu_principal():
    """Exibe o menu e lida com a escolha do usuário."""
    while True:
        print("\n" + "=" * 30)
        print(" MENU DE GESTÃO ORÇAMENTÁRIA")
        print("=" * 30)
        print("1. Adicionar Transação")
        print("2. Calcular e Exibir Saldo")
        print("3. Sair")
        print("-" * 30)

        escolha = input("Escolha uma opção (1, 2 ou 3): ")

        if escolha == '1':
            adicionar_transacao()
        elif escolha == '2':
            calcular_saldo()
        elif escolha == '3':
            # Salva os dados antes de sair
            salvar_transacoes()
            print("\nPrograma finalizado. Volte sempre!")
            break
        else:
            print("\n[ERRO] Opção inválida. Tente novamente.")


# --- INICIALIZAÇÃO DO PROGRAMA ---
# Chama a função principal para iniciar o programa
if __name__ == "__main__":
    # Carrega os dados salvos antes de iniciar o menu
    carregar_transacoes()

    # Inicia o menu principal
    menu_principal()