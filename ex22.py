"""Crie uma classe Aluno com: nome e nota e um método para verificar se foi 
aprovado (nota ≥ 7). Peça a digitação de 3 alunos e mostre o resultado."""

class Aluno:
    def __init__(self, nome, nota):
        self.nome = nome
        self.nota = nota

    def verificar_aprovacao(self):
        if self.nota >= 7:
            return "Aprovado"
        else:
            return "Reprovado"


alunos = []

for i in range(3):
    print(f"\nAluno {i + 1}")
    nome = input("Nome: ")
    nota = float(input("Nota: "))

    aluno = Aluno(nome, nota)
    alunos.append(aluno)

print("\nResultado:")
for aluno in alunos:
    print(f"{aluno.nome} - Nota: {aluno.nota} - {aluno.verificar_aprovacao()}")