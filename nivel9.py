class ContaBancaria:
    def init(self, saldo_inicial):
        self.saldo = saldo_inicial

        if saldo_inicial <= 500:
            self.cheque_especial = 50
        else:
            self.cheque_especial = saldo_inicial * 0.5

        self.usado_cheque = 0

def consultar_saldo(self):
    print(f"Saldo: R$ {self.saldo:.2f}")

def consultar_cheque(self):
    print(f"Cheque especial disponível: R$ {self.cheque_especial:.2f}")

def depositar(self, valor):
    if self.usado_cheque > 0:
        taxa = self.usado_cheque * 0.20
        total = self.usado_cheque + taxa

        if valor >= total:
            valor -= total
            self.cheque_especial += self.usado_cheque
            self.usado_cheque = 0

    self.saldo += valor
    print("Depósito realizado!")

def sacar(self, valor):

    limite_total = self.saldo + self.cheque_especial

    if valor > limite_total:
        print("Saldo insuficiente!")
        return

    if valor <= self.saldo:
        self.saldo -= valor
    else:
        restante = valor - self.saldo
        self.saldo = 0
        self.cheque_especial -= restante
        self.usado_cheque += restante

    print("Saque realizado!")

def pagar_boleto(self, valor):
    self.sacar(valor)

def usando_cheque(self):
    if self.usado_cheque > 0:
        print("Conta utilizando cheque especial.")
    else:
        print("Conta NÃO está utilizando cheque especial.")

saldo = float(input("Informe o depósito inicial: R$ "))
conta = ContaBancaria(saldo)

while True:

    print("\n===== MENU =====")
    print("1 - Consultar saldo")
    print("2 - Consultar cheque especial")
    print("3 - Depositar")
    print("4 - Sacar")
    print("5 - Pagar boleto")
    print("6 - Verificar cheque especial")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        conta.consultar_saldo()

    elif opcao == "2":
        conta.consultar_cheque()

    elif opcao == "3":
        valor = float(input("Valor depósito: "))
        conta.depositar(valor)

    elif opcao == "4":
        valor = float(input("Valor saque: "))
        conta.sacar(valor)

    elif opcao == "5":
        valor = float(input("Valor boleto: "))
        conta.pagar_boleto(valor)

    elif opcao == "6":
        conta.usando_cheque()

    elif opcao == "0":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")