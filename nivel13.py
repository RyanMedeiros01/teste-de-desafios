class Usuario:
    def __init__(self, nome, email, senha):
        self.__nome = nome
        self.__email = email
        self.__senha = senha

def get_nome(self):
    return self.__nome

def set_nome(self, nome):
    self.__nome = nome

def get_email(self):
    return self.__email

def set_email(self, email):
    self.__email = email

def alterar_senha(self, nova_senha):
    self.__senha = nova_senha

def login(self):
    print(f"{self.__nome} realizou login.")

def logoff(self):
    print(f"{self.__nome} realizou logoff.")

class Gerente(Usuario):
    def __init__(self, nome, email, senha):
        super().__init__(nome, email, senha)
        self.administrador = True

def gerar_relatorio(self):
    print("Relatório financeiro gerado.")

def consultar_vendas(self):
    print("Consultando vendas...")


class Vendedor(Usuario):
    def __init__(self, nome, email, senha):
        super().__init__(nome, email, senha)
        self.administrador = False
        self.vendas = 0

def realizar_venda(self):
    self.vendas += 1
    print("Venda realizada.")

def consultar_vendas(self):
    print(f"Quantidade de vendas: {self.vendas}")

class Atendente(Usuario):
    def __init__(self, nome, email, senha):
        super().__init__(nome, email, senha)
        self.administrador = False
        self.caixa = 0

def receber_pagamento(self, valor):
    self.caixa += valor

def fechar_caixa(self):
    print(f"Valor em caixa: R$ {self.caixa:.2f}")


gerente = Gerente("Ryan", "[ryan@email.com](mailto:ryan@email.com)", "123")
gerente.login()
gerente.gerar_relatorio()

vendedor = Vendedor("Pedro", "[pedro@email.com](mailto:pedro@email.com)", "123")
vendedor.realizar_venda()
vendedor.realizar_venda()
vendedor.consultar_vendas()

atendente = Atendente("Maria", "[maria@email.com](mailto:maria@email.com)", "123")
atendente.receber_pagamento(150)
atendente.fechar_caixa()
