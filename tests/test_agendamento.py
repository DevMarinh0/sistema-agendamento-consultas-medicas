import pytest
from src.agendamento import Agendamento
from src.paciente import Paciente
from src.medico import Medico

class TestAgendamento:

    @pytest.fixture
    def paciente_ativo(self):
        return Paciente("Bruno", "05331024211", True)

    @pytest.fixture
    def paciente_inativo(self):
        return Paciente("Elias", "39086742378", False)

    @pytest.fixture
    def medico_disponivel(self):
        agenda_horarios = ["2025-10-20 10:00", "2025-10-20 11:00"]
        m = Medico("Dr. Carlos", "Cardiologia")
        
        for horario in agenda_horarios:
            m.adicionar_horario(horario)
            
        return m

    def test_inicializacao(self, paciente_ativo, medico_disponivel):
        horario = "2025-10-20 10:00"
        ag = Agendamento(paciente_ativo, medico_disponivel, horario)
        assert ag.paciente == paciente_ativo
        assert ag.medico == medico_disponivel
        assert ag.horario == horario
        assert ag.status == "CRIADO"

    def test_confirmar_sucesso(self, paciente_ativo, medico_disponivel):
        horario = "2025-10-20 10:00"
        ag = Agendamento(paciente_ativo, medico_disponivel, horario)
        
        ag.confirmar()
        
        assert ag.status == "CONFIRMADO"
        assert horario not in ag.medico.agenda

    def test_confirmar_medico_indisponivel(self, paciente_ativo, medico_disponivel):
        horario_indisponivel = "2025-10-20 12:00"
        ag = Agendamento(paciente_ativo, medico_disponivel, horario_indisponivel)
        
        with pytest.raises(ValueError, match="medico nao disponiel nesse horario"):
            ag.confirmar()
        
        assert ag.status == "CRIADO"
        assert horario_indisponivel not in ag.medico.agenda

    def test_confirmar_paciente_inativo(self, paciente_inativo, medico_disponivel):
        horario = "2025-10-20 10:00"
        ag = Agendamento(paciente_inativo, medico_disponivel, horario)
        
        with pytest.raises(ValueError, match="paciente inativo nao pode fazer agendamentos"):
            ag.confirmar()
        
        assert ag.status == "CRIADO"
        assert horario in ag.medico.agenda

    def test_realizar_sucesso(self, paciente_ativo, medico_disponivel):
        ag = Agendamento(paciente_ativo, medico_disponivel, "2025-10-20 10:00")
        ag.confirmar()
        
        ag.realizar()
        
        assert ag.status == "REALIZADO"

    def test_realizar_erro_nao_confirmado(self, paciente_ativo, medico_disponivel):
        ag = Agendamento(paciente_ativo, medico_disponivel, "2025-10-20 10:00")
        
        with pytest.raises(ValueError, match="agendamento precisa ser confirmado para ser realizado"):
            ag.realizar()
        
        assert ag.status == "CRIADO"

    def test_cancelar_no_estado_criado(self, paciente_ativo, medico_disponivel):
        horario = "2025-10-20 10:00"
        ag = Agendamento(paciente_ativo, medico_disponivel, horario)
        
        ag.cancelar()
        
        assert ag.status == "CANCELADO"
        assert horario in ag.medico.agenda

    def test_cancelar_no_estado_confirmado_libera_horario(self, paciente_ativo, medico_disponivel):
        horario = "2025-10-20 10:00"
        ag = Agendamento(paciente_ativo, medico_disponivel, horario)
        ag.confirmar()
        
        ag.cancelar()
        
        assert ag.status == "CANCELADO"
        assert horario in ag.medico.agenda

    def test_cancelar_no_estado_realizado_nao_libera_horario(self, paciente_ativo, medico_disponivel):
        horario = "2025-10-20 10:00"
        ag = Agendamento(paciente_ativo, medico_disponivel, horario)
        ag.confirmar()
        ag.realizar()
        
        ag.cancelar()
        
        assert ag.status == "CANCELADO"
        assert horario not in ag.medico.agenda