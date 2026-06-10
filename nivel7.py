primeiro = int(input("Digite o primeiro número: "))
segundo = int(input("Digite o segundo número (maior que o primeiro): "))

opcao = input("Digite 'par' ou 'impar': ").lower()

for i in range(segundo, primeiro - 1, -1):

    if opcao == "par" and i % 2 == 0:
        print(i)

    elif opcao == "impar" and i % 2 != 0:
        print(i)