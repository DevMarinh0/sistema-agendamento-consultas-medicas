
from src.paciente import Paciente
from src.medico import Medico
class Agendamento:
    """Controla o ciclo de vida de uma consulta médica."""
    def __init__(self, paciente, medico, horario: str):
        self.paciente = paciente
        self.medico = medico
        self.horario = horario
        self.status = "CRIADO"

    def confirmar(self):
        if self.medico.disponivel(self.horario) and self.paciente.ativo:
            self.medico.remover_horario(self.horario)
            self.status = "CONFIRMADO"
        elif not self.medico.disponivel(self.horario):
            raise ValueError("medico nao disponiel nesse horario")
        elif not self.paciente.ativo:
            raise ValueError("paciente inativo nao pode fazer agendamentos")

    def realizar(self):
        if self.status == "CONFIRMADO":
            self.status = "REALIZADO"
        else:
            raise ValueError("agendamento precisa ser confirmado para ser realizado")

    def cancelar(self):
        if self.status == "REALIZADO":
            self.status = "CANCELADO"
            return
        
        if self.status == "CONFIRMADO":
            self.medico.adicionar_horario(self.horario)
        
        self.status = "CANCELADO"