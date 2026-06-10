# As maçãs custam R$ 1.30 cada se forem compradas menos de uma dúzia, 
# e R$ 1.00 se forem compradas pelo menos 12. Escreva um programa que leia 
# o número de maçãs compradas, calcule e escreva o custo total da compra

num_maca = float(input("Quantas maçãs você deseja comprar? "))
if num_maca < 12:
    maca_onze = (num_maca*1.30)
    print(f"O valor total das suas maçãs são R${maca_onze}")

if num_maca >= 12:
    maca_duzia = (num_maca*1.00)
    print(f"O valor total das suas maçãs são R${maca_duzia}. Desconto de 30 centavos na un. aplicado.")