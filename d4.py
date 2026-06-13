class Pessoa:

    def __init__(self, nome, rg, cpf, endereco, data_nascimento):
        self.nome = nome
        self.rg = rg
        self.cpf = cpf
        self.endereco = endereco
        self.data_nascimento = data_nascimento

    def exibir_dados(self):
        print(f"Nome: {self.nome}")
        print(f"RG: {self.rg}")
        print(f"CPF: {self.cpf}")
        print(f"Endereço: {self.endereco}")
        print(f"Data de Nascimento: {self.data_nascimento}")


class Aluno(Pessoa):

    def __init__(self, nome, rg, cpf, endereco, data_nascimento,
                 codigo_aluno, curso, data_ingresso,
                 semestre, valor_mensalidade):

        super().__init__(
            nome, rg, cpf, endereco, data_nascimento
        )

        self.codigo_aluno = codigo_aluno
        self.curso = curso
        self.data_ingresso = data_ingresso
        self.semestre = semestre
        self.valor_mensalidade = valor_mensalidade


class Professor(Pessoa):

    def __init__(self, nome, rg, cpf, endereco, data_nascimento,
                 codigo_funcionario, disciplinas, data_admissao):

        super().__init__(
            nome, rg, cpf, endereco, data_nascimento
        )

        self.codigo_funcionario = codigo_funcionario
        self.disciplinas = disciplinas
        self.data_admissao = data_admissao


class Estagiario(Pessoa):

    def __init__(self, nome, rg, cpf, endereco, data_nascimento,
                 codigo_estagiario, codigo_aluno,
                 data_inicio_estagio, valor_bolsa):

        super().__init__(
            nome, rg, cpf, endereco, data_nascimento
        )

        self.codigo_estagiario = codigo_estagiario
        self.codigo_aluno = codigo_aluno
        self.data_inicio_estagio = data_inicio_estagio
        self.valor_bolsa = valor_bolsa