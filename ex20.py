"""Leia nome, sexo e idade de várias pessoas, salvando cada um em um dicionário e todos os dicionários em uma lista.
Mostre:
a) Quantas pessoas foram cadastradas.
b) A média de idade.
c) Lista com as mulheres.
d) Lista de pessoas com idade acima da média."""

pessoas = []
soma_idades = 0

while True:
    pessoa = {}

    pessoa["nome"] = input("Nome: ")
    pessoa["sexo"] = input("Sexo [M/F]: ").upper()
    pessoa["idade"] = int(input("Idade: "))

    soma_idades += pessoa["idade"]
    pessoas.append(pessoa.copy())

    continuar = input("Deseja continuar? [S/N]: ").upper()

    if continuar == "N":
        break

media = soma_idades / len(pessoas)

mulheres = []
acima_media = []

for pessoa in pessoas:
    if pessoa["sexo"] == "F":
        mulheres.append(pessoa["nome"])

    if pessoa["idade"] > media:
        acima_media.append(pessoa)

print("-" * 40)
print(f"A) Foram cadastradas {len(pessoas)} pessoas.")

print(f"B) A média de idade é {media:.2f} anos.")

print(f"C) Lista das mulheres:")
for mulher in mulheres:
    print(mulher)

print("D) Pessoas com idade acima da média:")
for pessoa in acima_media:
    print(
        f'Nome: {pessoa["nome"]}, '
        f'Sexo: {pessoa["sexo"]}, '
        f'Idade: {pessoa["idade"]}'
    )