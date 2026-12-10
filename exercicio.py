import os

def limpar_ecra2():
    """Limpa a consola (Windows, macOS ou Linux)."""
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")
# ---------- Funções ----------
def limpar_ecra1():
    """Limpa a consola usando códigos ANSI."""
    print("\033[H\033[J", end="")


# ---- coloquei esta depois da aula, utilizar sempre que querem ver a ficha de um socio
# ---- visualmente fica mais engraçado
def mostrar_socio(cliente):
    """Mostra a ficha completa de um sócio."""
    imc = cliente["peso"] / cliente["altura"] ** 2
    print(f"{' FICHA DE SÓCIO ':=^30}")
    print(f"{'N.º sócio:':<12}{cliente['socio']:>18}")
    print(f"{'Nome:':<12}{cliente['nome']:>18}")
    print(f"{'Idade:':<12}{cliente['idade']:>13} anos")
    print(f"{'Peso:':<12}{cliente['peso']:>15.1f} kg")
    print(f"{'Altura:':<12}{cliente['altura']:>16.2f} m")
    print(f"{'IMC:':<12}{imc:>18.1f}")
    print("=" * 30)



def imprimir_socio(c):
    print(f"{c['socio']:>4}  {c['nome']:<10}{c['idade']:>6}{c['peso']:>8.1f}{c['altura']:>8.2f}")
    

def listar_socios(lista):
    """ listar todos os sócios """
    if len(lista) == 0:
        print("Não há sócios.")
        return
    print(f"{'N.º':>4}  {'Nome':<10}{'Idade':>6}{'Peso':>8}{'Altura':>8}")
    print("-" * 36)
    for c in lista:
        imprimir_socio(c)

        
def novo_socio():
    """ criar nova ficha de sócio """
    """ devolve a ficha de novo sócio (dicionário) """
    ficha = {
        "socio": 0, 
        "nome": input("Nome: "),   
        "idade": int(input("Idade: ")), 
        "peso": float(input("Peso: ")),
        "altura": float(input("Altura: "))
    }
    return ficha

def procurar_socio(lista):
    """ devolve ficha do socio """
    nome = input("Nome: ")

    resultados = []
    for s in lista:
        if nome.lower() == s["nome"].lower():
            resultados.append(s)

    if len(resultados) == 0:
        print("Não existe sócio!!")
        return None
    
    if len(resultados) == 1:
        return resultados[0]

    listar_socios(resultados)
    n = int(input("nº Sócio: "))

    for s in resultados:
        if n == s["socio"]:
            return s

    return None
            


clientes = [
    {"socio": 1, "nome": "Ana",   "idade": 23, "peso": 62.5, "altura": 1.68},
    {"socio": 2, "nome": "Rui",   "idade": 31, "peso": 80.0, "altura": 1.80},
    {"socio": 3, "nome": "Marta", "idade": 17, "peso": 55.0, "altura": 1.62},
    {"socio": 4, "nome": "joao", "idade": 45, "peso": 95.0, "altura": 1.75},
    {"socio": 5, "nome": "ivan",   "idade": 31, "peso": 80.0, "altura": 1.80},
    {"socio": 6, "nome": "ana", "idade": 17, "peso": 55.0, "altura": 1.62},
    {"socio": 8, "nome": "Mário", "idade": 45, "peso": 95.0, "altura": 1.75}
]
proximo_socio = 9


opcao = ""
while opcao != "0":
    #limpar_ecra()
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
    elif opcao == "2":
        nova_ficha = novo_socio()
        nova_ficha["socio"] = proximo_socio
        clientes.append(nova_ficha)
        proximo_socio  += 1

    elif opcao == "5":
        # ver ficha de socio
        ficha = procurar_socio(clientes)

        if ficha != None:
            print(f"{'N.º':>4}  {'Nome':<10}{'Idade':>6}{'Peso':>8}{'Altura':>8}")
            print("-" * 36)
            #imprimir_socio(ficha)
            mostrar_socio(ficha)

    elif opcao == "0":
        print("Até breve!")

    else:
        print("Opção inválida.")





