import random

class Conta:

    def __init__(self, nome, limite):
        self.nome = nome
        self.numero_conta = random.randint(10000, 99999)
        self.saldo = 0.0
        self.limite = limite

    def depositar(self, valor):
        self.saldo += valor
        print("Depósito realizado com sucesso!")

    def sacar(self, valor):

        if valor <= self.saldo + self.limite:
            self.saldo -= valor
            print("Saque realizado com sucesso!")
        else:
            print("Saldo insuficiente!")

    def extrato(self):
        print("\n===== EXTRATO =====")
        print(f"Cliente: {self.nome}")
        print(f"Conta: {self.numero_conta}")
        print(f"Saldo: R$ {self.saldo:.2f}")
        print(f"Limite: R$ {self.limite:.2f}")
        print("===================")


contas = []

def criar_conta():

    nome = input("Nome do cliente: ")

    try:
        limite = float(input("Limite da conta: "))
    except ValueError:
        print("Limite inválido!")
        return

    conta = Conta(nome, limite)

    contas.append(conta)

    print("\nConta criada com sucesso!")
    print(f"Número da conta: {conta.numero_conta}")

def localizar_conta(numero):

    for conta in contas:
        if conta.numero_conta == numero:
            return conta

    return None

while True:

    print("\n===== BANCO =====")
    print("1 - Criar Conta")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Extrato")
    print("5 - Mostrar Contas")
    print("6 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":

        criar_conta()

    elif opcao == "2":

        try:
            numero = int(input("Número da conta: "))
            valor = float(input("Valor do depósito: "))

            conta = localizar_conta(numero)

            if conta:
                conta.depositar(valor)
            else:
                print("Conta não encontrada!")

        except ValueError:
            print("Valor inválido!")

    elif opcao == "3":

        try:
            numero = int(input("Número da conta: "))
            valor = float(input("Valor do saque: "))

            conta = localizar_conta(numero)

            if conta:
                conta.sacar(valor)
            else:
                print("Conta não encontrada!")

        except ValueError:
            print("Valor inválido!")

    elif opcao == "4":

        try:
            numero = int(input("Número da conta: "))

            conta = localizar_conta(numero)

            if conta:
                conta.extrato()
            else:
                print("Conta não encontrada!")

        except ValueError:
            print("Número inválido!")

    elif opcao == "5":

        print("\n===== CONTAS CADASTRADAS =====")

        for conta in contas:
            print(
                f"Conta: {conta.numero_conta} | "
                f"Cliente: {conta.nome} | "
                f"Saldo: R$ {conta.saldo:.2f}"
            )

    elif opcao == "6":

        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida!")
        continue