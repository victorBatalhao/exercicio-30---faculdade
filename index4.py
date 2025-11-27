class Estoque:
    def verificar(self, produto):
        print(f"[Estoque] {produto} disponível")
        return True


class Pagamento:
    def processar(self, valor):
        print(f"[Pagamento] Pagamento de R${valor} aprovado!")
        return True


class Notificacao:
    def enviar(self, usuario):
        print(f"[Notificação] Mensagem enviada para {usuario}")


# Facade
class LojaFacade:
    def __init__(self):
        self.estoque = Estoque()
        self.pagamento = Pagamento()
        self.notificacao = Notificacao()

    def realizarCompra(self, produto, valor, usuario):
        if self.estoque.verificar(produto) and self.pagamento.processar(valor):
            self.notificacao.enviar(usuario)
            print("Compra concluída com sucesso! 🛒✨")


# Teste
loja = LojaFacade()
loja.realizarCompra("Headset Gamer", 299.90, "Victor")
