class MaquinaBanho:
    def init(self):
        self.agua = 0
        self.shampoo = 0
        self.pet = False
        self.pet_limpo = False
        self.precisa_limpeza = False

def abastecer_agua(self):
    if self.agua + 2 <= 30:
        self.agua += 2
        print(f"Água: {self.agua} litros")
    else:
        print("Tanque de água cheio!")

def abastecer_shampoo(self):
    if self.shampoo + 2 <= 10:
        self.shampoo += 2
        print(f"Shampoo: {self.shampoo} litros")
    else:
        print("Reservatório de shampoo cheio!")

def verificar_agua(self):
    print(f"Água disponível: {self.agua} litros")

def verificar_shampoo(self):
    print(f"Shampoo disponível: {self.shampoo} litros")

def colocar_pet(self):
    if self.precisa_limpeza:
        print("A máquina precisa ser limpa antes.")
        return

    if self.pet:
        print("Já existe um pet na máquina.")
    else:
        self.pet = True
        self.pet_limpo = False
        print("Pet colocado na máquina.")

def dar_banho(self):
    if not self.pet:
        print("Não há pet na máquina.")
        return

    if self.agua < 10:
        print("Água insuficiente.")
        return

    if self.shampoo < 2:
        print("Shampoo insuficiente.")
        return

    self.agua -= 10
    self.shampoo -= 2
    self.pet_limpo = True

    print("Banho realizado com sucesso!")

def verificar_pet(self):
    if self.pet:
        print("Existe um pet na máquina.")
    else:
        print("Não existe pet na máquina.")

def retirar_pet(self):
    if not self.pet:
        print("Não existe pet para retirar.")
        return

    if not self.pet_limpo:
        self.precisa_limpeza = True

    self.pet = False
    print("Pet retirado.")

def limpar_maquina(self):
    if self.agua < 3:
        print("Água insuficiente para limpeza.")
        return

    if self.shampoo < 1:
        print("Shampoo insuficiente para limpeza.")
        return

    self.agua -= 3
    self.shampoo -= 1
    self.precisa_limpeza = False

    print("Máquina limpa com sucesso!")

maquina = MaquinaBanho()

while True:

    print("\n===== PET SHOP =====")
    print("1 - Dar banho")
    print("2 - Abastecer água")
    print("3 - Abastecer shampoo")
    print("4 - Verificar água")
    print("5 - Verificar shampoo")
    print("6 - Verificar pet")
    print("7 - Colocar pet")
    print("8 - Retirar pet")
    print("9 - Limpar máquina")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        maquina.dar_banho()

    elif opcao == "2":
        maquina.abastecer_agua()

    elif opcao == "3":
        maquina.abastecer_shampoo()

    elif opcao == "4":
        maquina.verificar_agua()

    elif opcao == "5":
        maquina.verificar_shampoo()

    elif opcao == "6":
        maquina.verificar_pet()

    elif opcao == "7":
        maquina.colocar_pet()

    elif opcao == "8":
        maquina.retirar_pet()

    elif opcao == "9":
        maquina.limpar_maquina()

    elif opcao == "0":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")