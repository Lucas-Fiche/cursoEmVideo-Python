class ContaBancaria:
    """
    Cria uma conta bancária e permite fazer saques e depósitos.
    """
    def __init__(self, id, titular, saldo = 0):
        self.id = id
        self.titular = titular
        self.saldo = saldo
        print(f'Conta {self.id} criada com sucesso! Saldo de R${self.saldo}.')

    def __str__(self):
        return f'ID da Conta: {self.id} | Nome do Titular: {self.titular} | Saldo: R${self.saldo:.2f}'
    
    def depositar(self, valor):
        if valor > 0:
            self.saldo = self.saldo + valor
        else:
            print('Valor de depósito inválido!')

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo = self.saldo - valor
        else:
            print('Valor de saque inválido!')

c1 = ContaBancaria(112, 'Lucas', 3000)
print(c1)

c1.sacar(3500)
print(c1)