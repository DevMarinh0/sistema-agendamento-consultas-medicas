class Paciente:
    """Representa um paciente cadastrado no sistema."""
    def __init__(self, nome: str, cpf: str, ativo: bool = True):
        #so passa se for 11 digitos numericos 
        if len(cpf) != 11 or not cpf.isdigit():
            raise ValueError("cpf deve conter 11 digitos numericos ")

        self.nome = nome
        self.cpf = cpf
        self.ativo = ativo
