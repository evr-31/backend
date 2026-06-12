# Peça para digitar 6 números inteiros, calcule a média destes números, depois crie 
# 2 listas, uma com os números maiores que a média, e outra com os menores que a média,
# mostre a lista original e as outras duas listas.

print(f"Digite seis números inteiros para calcular a média entre eles.")

num1 = int(input("Primeiro: "))
num2 = int(input("Segundo: "))
num3 = int(input("Terceiro: "))
num4 = int(input("Quarto: "))
num5 = int(input("Quinto: "))
num6 = int(input("Sexto: "))

lista = [num1, num2, num3, num4, num5, num6]
media = sum(lista) / len(lista)

maiores = []
menores = []

for numero in lista:
    if numero > media:
        maiores.append(numero)
    elif numero < media:
        menores.append(numero)

print(f"Média: {media:.2f}")
print(f"Lista original: {lista}")
print(f"Maiores que a média: {maiores}")
print(f"Menores que a média: {menores}")