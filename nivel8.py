primeiro_numero = int(input("Digite o número inicial: "))

while True:

    numero = int(input("Digite outro número: "))

    if numero < primeiro_numero:
        print("Número ignorado.")
        continue

    if numero % primeiro_numero == 0:
        print("Divisão exata. Continuando...")
    else:
        print("Resto diferente de zero. Encerrando...")
    break