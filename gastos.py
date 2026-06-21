gastos = []


def formatar(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


while True:
    print("\n--- CONTROLE DE GASTOS ---")
    print("1. Adicionar gasto")
    print("2. Ver gastos")
    print("3. Ver total gasto")
    print("4. Ver gastos por categoria")
    print("5. Sair")


    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        valor = float(input("Digite o valor: "))
        categoria = input("Digite a categoria: ")
        descricao = input("Descrição: ")

        gasto = {
            "valor": valor,
            "categoria": categoria,
            "descricao": descricao
            }

        gastos.append(gasto)
        print("\nGasto adicionado com sucesso")

    elif opcao == "2":
        print("\n--- LISTA DE GASTOS ---")
        for g in gastos:
            print(f"{g['descricao']} | {formatar(g['valor'])} ({g['categoria']})")

    elif opcao == "3":
        print("\n--- TOTAL GASTO ---\n")
        total = 0
        for g in gastos:
            total += g['valor']

        print(formatar(total))

    elif opcao == "4":
        buscar_categoria = input("\nDigite a categoria: ")
        total = 0

        for g in gastos:
            if g['categoria'].lower() == buscar_categoria.lower():
                total += g["valor"] 

        print(f"Total na categoria {buscar_categoria}: {formatar(total)}")

    elif opcao == "5":
        print("Saindo...")
        break

    else:
        print("Opção inválida! Digite novamente...")