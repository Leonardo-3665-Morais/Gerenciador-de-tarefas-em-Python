# ==========================================
# GERENCIADOR DE TAREFAS - VERSÃO DIDÁTICA
# ==========================================

def main():
    # Lista principal que vai guardar todas as tarefas.
    # Cada tarefa será um dicionário com: descricao, responsavel, prioridade e status.
    tarefas = []

    while True:
        # Limpa a tela e mostra o menu
        print("\n" + "=" * 40)
        print("📝 GERENCIADOR DE TAREFAS")
        print("=" * 40)
        print("1. Adicionar nova tarefa")
        print("2. Listar todas as tarefas")
        print("3. Alterar status de uma tarefa")
        print("4. Filtrar por responsável")
        print("5. Filtrar por prioridade")
        print("6. Relatório de produtividade")
        print("7. Remover tarefas concluídas")
        print("8. Sair")
        print("=" * 40)
        
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            adicionar_tarefa(tarefas)
        elif opcao == "2":
            listar_tarefas(tarefas, "LISTA COMPLETA")
        elif opcao == "3":
            alterar_status(tarefas)
        elif opcao == "4":
            filtrar_responsavel(tarefas)
        elif opcao == "5":
            filtrar_prioridade(tarefas)
        elif opcao == "6":
            gerar_relatorio(tarefas)
        elif opcao == "7":
            remover_concluidas(tarefas)
        elif opcao == "8":
            print("👋 Saindo do sistema. Até mais!")
            break
        else:
            print("⚠️ Opção inválida. Digite um número de 1 a 8.")

        # Pausa para o usuário ler a mensagem antes de voltar ao menu
        input("\nPressione Enter para continuar...")


# ==========================================
# FUNÇÕES DO SISTEMA
# ==========================================

def adicionar_tarefa(lista):
    print("\n➕ ADICIONAR NOVA TAREFA")
    descricao = input("Descrição da tarefa: ").strip()
    responsavel = input("Responsável: ").strip()
    prioridade = input("Prioridade (Alta, Média ou Baixa): ").strip()

    # Validação simples da prioridade
    if prioridade not in ["Alta", "Média", "Baixa"]:
        print("⚠️ Prioridade inválida! Use exatamente: Alta, Média ou Baixa.")
        return

    # Cria um dicionário com os dados da tarefa
    nova_tarefa = {
        "descricao": descricao,
        "responsavel": responsavel,
        "prioridade": prioridade,
        "status": "Pendente"  # Toda tarefa começa como Pendente
    }

    # Adiciona na lista principal
    lista.append(nova_tarefa)
    print("✅ Tarefa adicionada com sucesso!")


def listar_tarefas(lista, titulo):
    print(f"\n📋 {titulo}")
    if len(lista) == 0:
        print("   (Nenhuma tarefa cadastrada)")
        return

    # Mostra cada tarefa com seu número (índice + 1)
    for i in range(len(lista)):
        t = lista[i]
        numero = i + 1
        print(f"{numero}. [{t['status']}] {t['descricao']} | Resp: {t['responsavel']} | Prioridade: {t['prioridade']}")


def alterar_status(lista):
    if len(lista) == 0:
        print("⚠️ Não há tarefas para alterar.")
        return

    listar_tarefas(lista, "ALTERAR STATUS")
    try:
        num = int(input("\nDigite o número da tarefa: "))
        # O índice da lista começa em 0, por isso subtraímos 1
        indice = num - 1

        if 0 <= indice < len(lista):
            tarefa = lista[indice]
            status_atual = tarefa["status"]

            # Lógica simples para ciclar os status
            if status_atual == "Pendente":
                tarefa["status"] = "Em andamento"
            elif status_atual == "Em andamento":
                tarefa["status"] = "Concluída"
            else:  # Se já está Concluída, volta para Pendente
                tarefa["status"] = "Pendente"

            print(f"🔄 Status alterado para: {tarefa['status']}")
        else:
            print("⚠️ Número da tarefa não existe.")
    except ValueError:
        print("⚠️ Digite apenas números inteiros.")


def filtrar_responsavel(lista):
    if len(lista) == 0:
        print("⚠️ Não há tarefas cadastradas.")
        return

    nome = input("\n🔍 Digite o nome do responsável: ").strip().lower()
    resultados = []

    # Percorre a lista e guarda apenas as que batem com o nome
    for t in lista:
        if nome in t["responsavel"].lower():
            resultados.append(t)

    if len(resultados) > 0:
        listar_tarefas(resultados, f"TAREFAS DE: {nome.title()}")
    else:
        print("❌ Nenhuma tarefa encontrada para esse responsável.")


def filtrar_prioridade(lista):
    if len(lista) == 0:
        print("⚠️ Não há tarefas cadastradas.")
        return

    prio = input("\n🔍 Filtrar por prioridade (Alta, Média ou Baixa): ").strip()
    if prio not in ["Alta", "Média", "Baixa"]:
        print("⚠️ Prioridade inválida.")
        return

    resultados = []
    for t in lista:
        if t["prioridade"] == prio:
            resultados.append(t)

    if len(resultados) > 0:
        listar_tarefas(resultados, f"PRIORIDADE: {prio}")
    else:
        print(f"❌ Nenhuma tarefa com prioridade {prio}.")


def gerar_relatorio(lista):
    print("\n📊 RELATÓRIO DE PRODUTIVIDADE")
    total = len(lista)
    if total == 0:
        print("   Não há dados para gerar o relatório.")
        return

    # Contadores manuais (mais fácil de entender que funções avançadas)
    concluidas = 0
    alta = 0
    media = 0
    baixa = 0

    for t in lista:
        if t["status"] == "Concluída":
            concluidas += 1
        if t["prioridade"] == "Alta":
            alta += 1
        elif t["prioridade"] == "Média":
            media += 1
        elif t["prioridade"] == "Baixa":
            baixa += 1

    # Cálculo da porcentagem
    porcentagem = (concluidas / total) * 100

    print(f"Total de tarefas:      {total}")
    print(f"Concluídas:            {concluidas}")
    print(f"Taxa de conclusão:     {porcentagem:.1f}%")
    print(f"Prioridade Alta:       {alta}")
    print(f"Prioridade Média:      {media}")
    print(f"Prioridade Baixa:      {baixa}")


def remover_concluidas(lista):
    # Primeiro, descobre quantas estão concluídas
    concluidas = []
    for t in lista:
        if t["status"] == "Concluída":
            concluidas.append(t)

    if len(concluidas) == 0:
        print("⚠️ Não há tarefas concluídas para remover.")
        return

    print(f"\n🗑️  Existem {len(concluidas)} tarefa(s) concluída(s).")
    modo = input("Deseja remover [T]odas ou [I]nformar índice? (T/I): ").strip().upper()

    confirma = input("⚠️ Esta ação não pode ser desfeita. Confirmar? (S/N): ").strip().upper()
    if confirma != "S":
        print("❌ Operação cancelada.")
        return

    if modo == "T":
        # Remove todas as concluídas criando uma nova lista apenas com as NÃO concluídas
        # Usamos [:] para atualizar a lista original sem perder a referência
        lista[:] = [t for t in lista if t["status"] != "Concluída"]
        print("✅ Todas as tarefas concluídas foram removidas.")

    elif modo == "I":
        listar_tarefas(concluidas, "TAREFAS CONCLUÍDAS DISPONÍVEIS")
        try:
            num = int(input("Digite o número da tarefa para remover: "))
            if 1 <= num <= len(concluidas):
                tarefa_alvo = concluidas[num - 1]
                lista.remove(tarefa_alvo)
                print("✅ Tarefa removida com sucesso.")
            else:
                print("⚠️ Número inválido.")
        except ValueError:
            print("⚠️ Digite apenas números inteiros.")
    else:
        print("⚠️ Opção inválida. Use T ou I.")


# ==========================================
# EXECUTA O PROGRAMA
# ==========================================
if __name__ == "__main__":
    main()