from rich import print
# Permite personalizar a impressão de dados na tela.

print('Olá, [red]mundo[/]! :earth_americas:')
print('Olá, [bold blue on white]pequeno Gafanhoto[/] :vulcan_salute:')

# Para listar todos os emojis da biblioteca, use:
# python -m rich.emoji

from rich.panel import Panel
# Permite criar painéis personalizados.

caixa = Panel("Esse aqui é um painel de exemplo", title="Mensagem", style="red", width=35)
print(caixa)

from rich.table import Table
# Permite criar tabelas personalizadas.

tabela = Table(title="tabela de Preços")

tabela.add_column("Nome", justify="right", style="red")
tabela.add_column("Preço", justify="center", style="blue")

tabela.add_row("Lápis", "R$1,50")
tabela.add_row("Borracha", "[green]R$5,00[/]")

print(tabela)

from rich import inspect
# Ao invés de utilizar:
print(int.__doc__)

# Utilize:
inspect(int)
# Função que melhora a visualização da documentação da classe int

from rich.traceback import install
install()

# Monitora todos os erros dos seus códigos em Python

def divisao(x, y):
    return x/y

print(divisao(5, 0)) # Erro de divisão por 0