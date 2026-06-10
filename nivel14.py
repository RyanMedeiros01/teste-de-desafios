from abc import ABC, abstractmethod

class Relogio(ABC):

    def __init__(self, hora, minuto, segundo):
        self.set_hora(hora)
        self.set_minuto(minuto)
        self.set_segundo(segundo)

# GETTERS

def get_hora(self):
    return self.__hora

def get_minuto(self):
    return self.__minuto

def get_segundo(self):
    return self.__segundo

# SETTERS

def set_hora(self, hora):
    self.__hora = hora

def set_minuto(self, minuto):
    if 0 <= minuto <= 59:
        self.__minuto = minuto
    else:
        raise ValueError("Minuto inválido")

def set_segundo(self, segundo):
    if 0 <= segundo <= 59:
        self.__segundo = segundo
    else:
        raise ValueError("Segundo inválido")

def exibir_hora(self):
    return f"{self.get_hora():02}:{self.get_minuto():02}:{self.get_segundo():02}"

@abstractmethod
def copiar_horario(self, outro_relogio):
    pass

class RelogioBrasileiro(Relogio):

    def set_hora(self, hora):
        if 0 <= hora <= 23:
            self._Relogio__hora = hora
        else:
            raise ValueError("Hora inválida para relógio brasileiro")

def copiar_horario(self, outro_relogio):
    self.set_hora(outro_relogio.get_hora() % 24)
    self.set_minuto(outro_relogio.get_minuto())
    self.set_segundo(outro_relogio.get_segundo())

class RelogioAmericano(Relogio):

    def set_hora(self, hora):

        if hora == 0:
            hora = 12

        if 1 <= hora <= 12:
            self._Relogio__hora = hora
        else:
            raise ValueError("Hora inválida para relógio americano")

def copiar_horario(self, outro_relogio):

    hora = outro_relogio.get_hora()

    if hora > 12:
        hora -= 12

    if hora == 0:
        hora = 12

    self.set_hora(hora)
    self.set_minuto(outro_relogio.get_minuto())
    self.set_segundo(outro_relogio.get_segundo())

# TESTE

print("=== RELÓGIO BRASILEIRO ===")
br = RelogioBrasileiro(15, 30, 45)
print(br.exibir_hora())

print()

print("=== RELÓGIO AMERICANO ===")
us = RelogioAmericano(3, 15, 20)
print(us.exibir_hora())

print()

print("=== COPIANDO HORÁRIO ===")
us.copiar_horario(br)

print("Relógio Brasileiro:", br.exibir_hora())
print("Relógio Americano:", us.exibir_hora())
