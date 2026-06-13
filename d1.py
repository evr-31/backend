"""Implemente um programa que leia o preço do produto (um número decimal positivo) e o código de promoção (uma string "S" ou "N"), separados por espaço em uma única linha.
O programa deve calcular e exibir o valor final do produto, com duas casas decimais, aplicando o desconto de 10% apenas se o código for "S"."""

def calcular_preco():
    try:
        # Lê a linha de entrada e remove espaços em branco extras
        linha = input().strip()
        if not linha:
            return

        entrada = linha.split()
        if len(entrada) < 2:
            print("Erro: Entrada incompleta. Digite o preço e o código (S/N).")
            return

        preco = float(entrada[0])
        codigo_promocao = entrada[1].upper()

        # Garante que o preço seja positivo
        preco_valido = max(0, preco)

        # Aplica 10% de desconto se o código for "S"
        valor_final = preco_valido * 0.90 if codigo_promocao == "S" else preco_valido

        print(f"{valor_final:.2f}")
    except ValueError:
        print("Erro: O valor digitado para o preço não é um número válido.")

if __name__ == "__main__":
    calcular_preco()