from rich import print
from rich.panel import Panel
class Churrasco :
  consumo_padrao:float = 0.400
  preco:float = 82.40

  def __init__(self, titulo, qtd_pessoas):
    self.titulo = titulo
    self.qtd_pessoas = qtd_pessoas


  def __str__(self):
    return f"Esse é o  {self.titulo} com {self.qtd_pessoas} convidados"

  def calcular_qtd_carne(self)-> float:
    return self.qtd_pessoas * Churrasco.consumo_padrao

  def calcular_custo_total(self)-> float:
    return self.calcular_qtd_carne() * Churrasco.preco

  def calcular_custo_individual(self)-> float:
    return self.calcular_custo_total() / self.qtd_pessoas

  def analisar(self):
    conteudo = f"Analisando {self.titulo} com {self.qtd_pessoas} convidados"
    conteudo += f"\nCada participante comerá {Churrasco.consumo_padrao}kg e cada kg custa {Churrasco.preco:,.2f}"
    conteudo += f"\nRecomendo comprar {self.calcular_qtd_carne():,.3f}kg de carne."
    conteudo += f"\nO custo total será de R${self.calcular_custo_total():,.2f}"
    conteudo += f"\nCada pessoa pagará R${self.calcular_custo_individual():,.2f} para participar."
    painel = Panel(conteudo, title=self.titulo, width=50)
    print(painel)

c1 = Churrasco("Churras dos amigos", 15)
c1.analisar()

c2 = Churrasco("Festa de fim de ano", 80)
c2.analisar()
