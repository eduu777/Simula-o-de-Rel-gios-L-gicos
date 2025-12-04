class Processo:
    def __init__(self, nome):
        self.nome = nome
        self.relogio = 0

    def evento_interno(self):
        self.relogio += 1
        print(f"{self.nome} executa evento interno -> L={self.relogio}")

    def envia_mensagem(self, para):
        self.relogio += 1
        print(f"{self.nome} envia mensagem para {para.nome} -> L={self.relogio}")
        para.recebe_mensagem(self.relogio, self)

    def recebe_mensagem(self, t, de):
        self.relogio = max(self.relogio, t)
        self.relogio += 1
        print(f"{self.nome} recebe mensagem de {de.nome} -> L={self.relogio}")


# Inicializa processos
P1, P2, P3 = Processo("P1"), Processo("P2"), Processo("P3")

# Sequência de eventos
P1.evento_interno()
P2.envia_mensagem(P3)
P1.envia_mensagem(P2)
P3.evento_interno()
P2.recebe_mensagem(P1.relogio, P1)
P2.envia_mensagem(P1)
P1.recebe_mensagem(P2.relogio, P2)
