

class Cliente:
    def __init__(self, codigo, nome, endereco, telefone, data_cadastro, limite_credito):
        self.codigo = codigo
        self.nome = nome
        self.endereco = endereco
        self.telefone = telefone
        self.data_cadastro = data_cadastro
        self.limite_credito = limite_credito


class Empresa(Cliente):
    def __init__(self, codigo, nome, endereco, telefone, data_cadastro,
                 limite_credito, cnpj, inscricao_estadual, data_fundacao):

        super().__init__(
            codigo, nome, endereco, telefone,
            data_cadastro, limite_credito
        )

        self.cnpj = cnpj
        self.inscricao_estadual = inscricao_estadual
        self.data_fundacao = data_fundacao


class ConsumidorFinal(Cliente):
    def __init__(self, codigo, nome, endereco, telefone, data_cadastro,
                 limite_credito, rg, cpf, sexo, data_nascimento):

        super().__init__(
            codigo, nome, endereco, telefone,
            data_cadastro, limite_credito
        )

        self.rg = rg
        self.cpf = cpf
        self.sexo = sexo
        self.data_nascimento = data_nascimento