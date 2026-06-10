# Faça um programa para ler o salário mensal atual de um funcionário e o percentual de reajuste. Calcular e escrever o valor do novo salário.

mes = float(input("Qual o seu salário mensal? "))

perc = float(input("Qual o percentual de reajuste a ser adicionado? "))

ajuste = mes*(perc /100)
novo_salario = mes + ajuste

print(f"O novo salário com reajuste aplicado será de R$ {novo_salario}.")