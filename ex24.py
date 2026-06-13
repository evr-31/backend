import random
import datetime

qtd_apostas = int(input("Quantidade de apostas: "))

while True:
    qtd_numeros = int(input("Quantidade de números por aposta (6 a 10): "))

    if 6 <= qtd_numeros <= 10:
        break

    print("Digite um valor entre 6 e 10.")

print("=== APOSTAS GERADAS ===")

for i in range(qtd_apostas):
    aposta = sorted(random.sample(range(1, 61), qtd_numeros))
    print(f"Aposta {i + 1}: {aposta}")

data_hora = datetime.datetime.now()

print("Data e hora da geração:")
print(data_hora.strftime("%d/%m/%Y %H:%M:%S"))