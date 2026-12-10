
clientes = [
    {"socio": 1, "nome": "Ana",   "idade": 23, "peso": 62.5, "altura": 1.68},
    {"socio": 2, "nome": "Rui",   "idade": 31, "peso": 80.0, "altura": 1.80},
    {"socio": 3, "nome": "Marta", "idade": 17, "peso": 55.0, "altura": 1.62},
    {"socio": 4, "nome": "Mário", "idade": 45, "peso": 95.0, "altura": 1.75}
]



if len(lista) == 0:
        print("Não há sócios.")
        return
    print(f"{'N.º':>4}  {'Nome':<10}{'Idade':>6}{'Peso':>8}{'Altura':>8}")
    print("-" * 36)
    for c in lista:
        print(f"{c['socio']:>4}  {c['nome']:<10}{c['idade']:>6}{c['peso']:>8.1f}{c['altura']:>8.2f}")

proximo_socio = 5

