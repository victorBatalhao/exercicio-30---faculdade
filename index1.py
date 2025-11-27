from abc import ABC, abstractmethod

# Flyweight
class PecaXadrez(ABC):
    def __init__(self, cor, tipo):
        self.cor = cor
        self.tipo = tipo  # Torre, Bispo, Cavalo, etc.

    @abstractmethod
    def mostrar(self, posicao):
        pass


class PecaConcreta(PecaXadrez):
    def mostrar(self, posicao):
        print(f"{self.tipo} ({self.cor}) em {posicao}")


# Flyweight Factory
class PecaFactory:
    _pecas = {}

    @staticmethod
    def get_peca(cor, tipo):
        chave = (cor, tipo)
        if chave not in PecaFactory._pecas:
            PecaFactory._pecas[chave] = PecaConcreta(cor, tipo)
        return PecaFactory._pecas[chave]


# Contexto (posição variável)
class PosicaoPeca:
    def __init__(self, peca, posicao):
        self.peca = peca
        self.posicao = posicao

    def exibir(self):
        self.peca.mostrar(self.posicao)


# Testando o Flyweight
p1 = PosicaoPeca(PecaFactory.get_peca("Branca", "Torre"), "A1")
p2 = PosicaoPeca(PecaFactory.get_peca("Branca", "Torre"), "A8")

p1.exibir()
p2.exibir()

print("Instâncias iguais?", p1.peca is p2.peca)
