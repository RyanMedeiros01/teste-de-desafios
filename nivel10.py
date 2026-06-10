class Carro:
    def __init__(self):
        self.ligado = False
        self.velocidade = 0
        self.marcha = 0

def ligar(self):
    if not self.ligado:
        self.ligado = True
        print("Carro ligado!")
    else:
        print("O carro já está ligado.")

def desligar(self):
    if self.velocidade == 0 and self.marcha == 0:
        self.ligado = False
        print("Carro desligado!")
    else:
        print("Para desligar, o carro deve estar parado e em ponto morto.")

def acelerar(self):
    if not self.ligado:
        print("O carro está desligado.")
        return

    if self.marcha == 0:
        print("Não é possível acelerar em ponto morto.")
        return

    if self.velocidade < 120:
        self.velocidade += 1
        print(f"Velocidade: {self.velocidade} km/h")
    else:
        print("Velocidade máxima atingida.")

def diminuir_velocidade(self):
    if not self.ligado:
        print("O carro está desligado.")
        return

    if self.velocidade > 0:
        self.velocidade -= 1

    print(f"Velocidade: {self.velocidade} km/h")

def verificar_velocidade(self):
    print(f"Velocidade atual: {self.velocidade} km/h")

def virar_esquerda(self):
    if 1 <= self.velocidade <= 40:
        print("Virando para a esquerda.")
    else:
        print("Só é possível virar entre 1 e 40 km/h.")

def virar_direita(self):
    if 1 <= self.velocidade <= 40:
        print("Virando para a direita.")
    else:
        print("Só é possível virar entre 1 e 40 km/h.")

def trocar_marcha(self, nova_marcha):

    if not self.ligado:
        print("O carro está desligado.")
        return

    if abs(nova_marcha - self.marcha) > 1:
        print("Não é permitido pular marchas.")
        return

    limites = {
        0: (0, 0),
        1: (0, 20),
        2: (21, 40),
        3: (41, 60),
        4: (61, 80),
        5: (81, 100),
        6: (101, 120)
    }

    minimo, maximo = limites[nova_marcha]

    if nova_marcha == 0:
        if self.velocidade == 0:
            self.marcha = 0
            print("Ponto morto.")
        else:
            print("O carro deve estar parado.")
        return

    if minimo <= self.velocidade <= maximo:
        self.marcha = nova_marcha
        print(f"Marcha alterada para {nova_marcha}.")
    else:
        print("Velocidade incompatível com essa marcha.")


carro = Carro()

while True:

    print("\n===== MENU CARRO =====")
    print("1 - Ligar")
    print("2 - Desligar")
    print("3 - Acelerar")
    print("4 - Diminuir velocidade")
    print("5 - Virar esquerda")
    print("6 - Virar direita")
    print("7 - Verificar velocidade")
    print("8 - Trocar marcha")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        carro.ligar()

    elif opcao == "2":
        carro.desligar()

    elif opcao == "3":
        carro.acelerar()

    elif opcao == "4":
        carro.diminuir_velocidade()

    elif opcao == "5":
        carro.virar_esquerda()

    elif opcao == "6":
        carro.virar_direita()

    elif opcao == "7":
        carro.verificar_velocidade()

    elif opcao == "8":
        marcha = int(input("Nova marcha (0 a 6): "))
        carro.trocar_marcha(marcha)

    elif opcao == "0":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")

