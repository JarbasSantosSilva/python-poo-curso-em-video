
from rich import print
from rich import inspect

class Funcionarios:
    #Atributos de Classe
    empresa = "Curso em Vídeo"

    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    

    def apresentar(self):
        return f"Olá, sou [blue] {self.nome}[/] e sou {self.cargo} do setor de {self.setor} da empresa {self.__class__.empresa}."

c1 = Funcionarios("João", "Contabilidade", "Contador")
print(c1.apresentar())
inspect(c1)

c2 = Funcionarios("Carlos", "TI", "Programador")
print(c2.apresentar())