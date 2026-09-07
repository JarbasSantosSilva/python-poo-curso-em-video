from rich import print
from rich.panel import Panel
from time import sleep

class Livro:
    
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas
        self.pagina_atual = 1

        print(f"Você acabou de abrir o livro [red]{self.titulo}[/] que tem {self.paginas} páginas no total. Você agora está na  página {self.pagina_atual}")

    def avancar_paginas(self, qtd = 1):
        cont = 0
        for pg in range(0, qtd, 1):
            if not self.fim_do_livro():
             self.pagina_atual += 1
             print(f"Pág{self.pagina_atual} :arrow_forward: ", end='')
             sleep(0.3)
             cont += 1
        print(f"[blue] Você avançou {cont} páginas e agora está na  página {self.pagina_atual}[/]")
        if self.fim_do_livro():
            print(f"Você chegou ao final do livro {self.titulo}")

    def fim_do_livro(self) -> bool:
        if self.pagina_atual == self.paginas:
            return True
        else:
            return False
        


    
l1 = Livro("Quem é você ?", int(10))
l1.avancar_paginas(4)
l1.avancar_paginas(4)
l1.avancar_paginas(4)
l1.avancar_paginas(4)
