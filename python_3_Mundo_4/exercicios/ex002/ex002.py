class Gafanhoto:
    """
    Classe Gafanhoto
    Recebe como parâmetros:
    - nome: Nome da Pessoa
    - idade: Idade da Pessoa

    Para usar: 

    var = Gafanhoto(nome, idade)
    """
    def  __init__(self, nome = "", idade = 0):
        self.nome = nome
        self.idade = idade

    # Métodos de Instância
    def aniversario(self):
        self.idade = self.idade + 1
    
    def __str__(self):
        return f'{self.nome} é Gafanhoto e tem {self.idade} anos de idade.'

# Declaração de Objetos
g1 = Gafanhoto("Maria", 17)
g1.aniversario()
print(g1)

g2 = Gafanhoto("José", 25)
g2.aniversario()
print(g2)

# print(g1.__doc__)