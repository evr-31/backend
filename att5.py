# Faça um programa que pergunte quanto a pessoa ganha por hora (salário por hora) e o número de
# horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês.

hora_ganho = float(input("Quanto você ganha por hora? "))

hora_trab = float(input("Quantas horas por mês você trabalha? "))

total = (hora_ganho*hora_trab)

print(f"O seu salário mensal é de R$ {total}.")