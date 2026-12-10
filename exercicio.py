opcao = ""
while opcao != "0":
    limpar_ecra()
    print(f"\n{' GINÁSIO ':=^30}")
    print("1 - Listar sócios")
    print("2 - Novo sócio")
    print("3 - Editar sócio")
    print("4 - Remover sócio")
    print("5 - Ver ficha de sócio")
    print("0 - Sair")
    opcao = input("Opção: ")

    if opcao == "1":
        listar_socios(clientes)

    elif opcao == "0":
        print("Até breve!")

    else:
        print("Opção inválida.")

