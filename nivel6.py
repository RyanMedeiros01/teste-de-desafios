altura = float(input("Digite sua altura (m): "))
peso = float(input("Digite seu peso (kg): "))

imc = peso / (altura * altura)

print(f"Seu IMC é: {imc:.2f}")

if imc <= 18.5:
    print("Abaixo do peso")

elif imc <= 24.9:
    print("Peso ideal")

elif imc <= 29.9:
    print("Levemente acima do peso")

elif imc <= 34.9:
    print("Obesidade Grau I")

elif imc <= 39.9:
    print("Obesidade Grau II (Severa)")

else:
    print("Obesidade Grau III (Mórbida)")