class MediatorHotel:
    def __init__(self):
        self.recepcao = None
        self.gerente = None

    def registrar_recepcao(self, recepcao):
        self.recepcao = recepcao

    def registrar_gerente(self, gerente):
        self.gerente = gerente

    def solicitar_reserva(self, hospede_nome):
        print(f"[Mediator] Reserva solicitada por {hospede_nome}")
        self.recepcao.tratar_reserva(hospede_nome)
        if hospede_nome.lower() == "john wick":  # 👀 Prioridade máxima
            self.gerente.autorizar_reserva_especial(hospede_nome)


class Usuario:
    def __init__(self, nome, mediator):
        self.nome = nome
        self.mediator = mediator


class Hospede(Usuario):
    def solicitar_reserva(self):
        self.mediator.solicitar_reserva(self.nome)


class Recepcionista(Usuario):
    def tratar_reserva(self, hospede_nome):
        print(f"[Recepção] Reserva registrada para {hospede_nome}")


class Gerente(Usuario):
    def autorizar_reserva_especial(self, hospede_nome):
        print(f"[Gerente] Reserva VIP para {hospede_nome} aprovada!")


# Teste
mediator = MediatorHotel()
recep = Recepcionista("Maria", mediator)
ger = Gerente("Carlos", mediator)
mediator.registrar_recepcao(recep)
mediator.registrar_gerente(ger)

h = Hospede("John Wick", mediator)
h.solicitar_reserva()
