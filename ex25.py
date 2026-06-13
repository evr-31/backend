numeros = []

while len(numeros) < 10:
    try:
        numero = int(input(f"Digite o {len(numeros)+1}º número (0 a 10): "))

        if numero < 0 or numero > 10:
            raise ValueError("Número fora do intervalo permitido.")

        numeros.append(numero)

    except Exception as erro:
        print(f"Entrada inválida!")
        print(f"Tipo da exceção: {type(erro).__name__}")
        print(f"Mensagem: {erro}\n")

media = sum(numeros) / len(numeros)

print("\nNúmeros válidos digitados:", numeros)
print(f"Média: {media:.2f}")