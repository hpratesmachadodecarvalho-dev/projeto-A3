# Controle Financeiro Pessoal

receitas = []
despesas = []

def adicionar_receita():
    valor = float(input("Digite o valor da receita: R$ "))
    receitas.append(valor)
    print("Receita cadastrada com sucesso!\n")

def adicionar_despesa():
    valor = float(input("Digite o valor da despesa: R$ "))
    despesas.append(valor)
    print("Despesa cadastrada com sucesso!\n")

def consultar_saldo():
    total_receitas = sum(receitas)
    total_despesas = sum(despesas)
    saldo = total_receitas - total_despesas

    print("\n===== SALDO ATUAL =====")
    print(f"Receitas: R$ {total_receitas:.2f}")
    print(f"Despesas: R$ {total_despesas:.2f}")
    print(f"Saldo: R$ {saldo:.2f}\n")

def relatorio():
    print("\n===== RELATÓRIO FINANCEIRO =====")

    print("\nReceitas:")
    for r in receitas:
        print(f"R$ {r:.2f}")

    print("\nDespesas:")
    for d in despesas:
        print(f"R$ {d:.2f}")

    print(f"\nTotal de Receitas: R$ {sum(receitas):.2f}")
    print(f"Total de Despesas: R$ {sum(despesas):.2f}")
    print(f"Saldo Final: R$ {sum(receitas) - sum(despesas):.2f}\n")

while True:

    print("===== CONTROLE FINANCEIRO =====")
    print("1 - Adicionar Receita")
    print("2 - Adicionar Despesa")
    print("3 - Consultar Saldo")
    print("4 - Relatório")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_receita()

    elif opcao == "2":
        adicionar_despesa()

    elif opcao == "3":
        consultar_saldo()

    elif opcao == "4":
        relatorio()

    elif opcao == "5":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida!\n")
