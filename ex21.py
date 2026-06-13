""""Crie uma classe Carro com: atributos: marca, modelo, ano, com o 
método: exibir_dados()
Peça para digitar os dados e crie um objeto e mostre seus dados"""

class Carro:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    def exibir_dados(self):
        print("\nDados do carro:")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Ano: {self.ano}")


marca = input("Digite a marca do carro: ")
modelo = input("Digite o modelo do carro: ")
ano = int(input("Digite o ano do carro: "))

carro1 = Carro(marca, modelo, ano)

carro1.exibir_dados()