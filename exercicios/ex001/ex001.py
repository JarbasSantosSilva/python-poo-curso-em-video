class Gafanhoto: # Declaração de classe
    def __init__(self): #Método construtor
        #instanciar atributo
        self.nome = ""
        self.idade = 0
        #instanciar método

    def aniversario(self):
            self.idade = self.idade + 1

    def mensagem(self):
            return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade."

g1 = Gafanhoto()
g1.nome = "Jarbas Santos"
g1.idade = 35

print(g1.mensagem())



        