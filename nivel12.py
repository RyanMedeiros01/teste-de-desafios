class Ingresso:
    def __init__(self, valor, filme, tipo_audio):
        self.valor = valor
        self.filme = filme
        self.tipo_audio = tipo_audio

def valor_real(self):
    return self.valor

class MeiaEntrada(Ingresso):
    def valor_real(self):
        return self.valor / 2

class IngressoFamilia(Ingresso):
    def __init__(self, valor, filme, tipo_audio, quantidade_pessoas):
        super().__init__(valor, filme, tipo_audio)
        self.quantidade_pessoas = quantidade_pessoas

def valor_real(self):
    total = self.valor * self.quantidade_pessoas

    if self.quantidade_pessoas > 3:
        total *= 0.95

    return total

print("=== INGRESSO NORMAL ===")
ingresso = Ingresso(40, "Vingadores", "Dublado")

print("Filme:", ingresso.filme)
print("Tipo:", ingresso.tipo_audio)
print("Valor:", ingresso.valor_real())

print("\n=== MEIA ENTRADA ===")
meia = MeiaEntrada(40, "Vingadores", "Legendado")

print("Filme:", meia.filme)
print("Tipo:", meia.tipo_audio)
print("Valor:", meia.valor_real())

print("\n=== INGRESSO FAMÍLIA ===")
familia = IngressoFamilia(40, "Vingadores", "Dublado", 5)

print("Filme:", familia.filme)
print("Tipo:", familia.tipo_audio)
print("Pessoas:", familia.quantidade_pessoas)
print("Valor:", familia.valor_real())
