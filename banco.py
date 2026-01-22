import json
import os

ARQUIVO = "armazenador.json"

def carregar_tarefas():
    if not os.path.exists(ARQUIVO):
        # Primeira vez: cria estrutura vazia
        return {"tarefas": []}
    
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            # Garante que a chave "tarefas" existe
            if "tarefas" not in dados:
                dados["tarefas"] = []
            return dados
    except Exception as e:
        print(f"Erro ao ler o arquivo: {e}")
        print("Começando com lista vazia...")
        return {"tarefas": []}


def salvar_tarefas(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)


def listar_tarefas(tarefas):
    if not tarefas:
        print("\nNenhuma tarefa cadastrada.")
        return
    print("\n=== TAREFAS ===")
    for i, tarefa in enumerate(tarefas, 1):
        status = "✓" if tarefa["concluida"] else "○"
        print(f"{i}. [{status}] {tarefa['descricao']}")


def atualizar_tarefa(tarefas, indice, nova_descricao):
    if 0 <= indice < len(tarefas):
        tarefas[indice]["descricao"] = nova_descricao
        return True
    return False


def deletar_tarefa(tarefas, indice):
    if 0 <= indice < len(tarefas):
        tarefas.pop(indice)
        return True
    return False


def main():
    while True:
        print("\n=== MENU DE TAREFAS ===")
        print("1 - Criar tarefa nova")
        print("2 - Consultar tarefas")   
        print("3 - Atualizar tarefa")
        print("4 - Deletar tarefa")
        print("5 - Marcar como concluída")
        print("6 - Sair") 
        
        opcao = input("\nDigite a opção desejada: ").strip()
        
        dados = carregar_tarefas()
        tarefas = dados["tarefas"]
        
        if opcao == "1":
            nova_descricao = input("Digite a descrição da nova tarefa: ").strip()
            if not nova_descricao:
                print("Descrição não pode ser vazia.")
                continue
            nova_tarefa = {"descricao": nova_descricao, "concluida": False}
            tarefas.append(nova_tarefa)
            salvar_tarefas(dados)
            print("✓ Tarefa adicionada com sucesso!")
            
        elif opcao == "2":
            listar_tarefas(tarefas)
            
        elif opcao == "3":
            listar_tarefas(tarefas)
            try:
                indice = int(input("Digite o número da tarefa a ser atualizada: ")) - 1
                nova_descricao = input("Digite a nova descrição: ").strip()
                if atualizar_tarefa(tarefas, indice, nova_descricao):
                    salvar_tarefas(dados)
                    print("✓ Tarefa atualizada com sucesso!")
                else:
                    print("Número de tarefa inválido.")
            except ValueError:
                print("Entrada inválida. Por favor, digite um número válido.")
        elif opcao == "4":
            listar_tarefas(tarefas)
            try:
                indice = int(input("Digite o número da tarefa a ser deletada: ")) - 1
                if deletar_tarefa(tarefas, indice):
                    salvar_tarefas(dados)
                    print("✓ Tarefa deletada com sucesso!")
                else:
                    print("Número de tarefa inválido.")
            except ValueError:
                print("Entrada inválida. Por favor, digite um número válido.")
        elif opcao == "5":
            listar_tarefas(tarefas)
            try:
                indice = int(input("Digite o número da tarefa a ser marcada como concluída: ")) - 1
                if 0 <= indice < len(tarefas):
                    tarefas[indice]["concluida"] = True
                    salvar_tarefas(dados)
                    print("✓ Tarefa marcada como concluída!")
                else:
                    print("Número de tarefa inválido.")
            except ValueError:
                print("Entrada inválida. Por favor, digite um número válido.")
        elif opcao == "6":
            print("Saindo do programa. Até mais!")
            break