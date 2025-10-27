import pytest
from src.medico import Medico

class TestMedico:

    @pytest.fixture
    def medico_simples(self):
        return Medico("Dr. Silva", "Ortopedia")

    def test_inicializacao(self, medico_simples):
        assert medico_simples.nome == "Dr. Silva"
        assert medico_simples.especialidade == "Ortopedia"
        assert medico_simples.agenda == []

    def test_adicionar_horario_sucesso(self, medico_simples):
        horario = "2025-10-27 15:00"
        medico_simples.adicionar_horario(horario)
        assert horario in medico_simples.agenda
        assert len(medico_simples.agenda) == 1

    def test_adicionar_horario_duplicado_nao_adiciona(self, medico_simples):
        horario = "2025-10-27 15:00"
        medico_simples.adicionar_horario(horario)
        medico_simples.adicionar_horario(horario)
        assert len(medico_simples.agenda) == 1

    def test_disponivel_retorna_true_quando_disponivel(self, medico_simples):
        horario = "2025-10-27 16:00"
        medico_simples.adicionar_horario(horario)
        assert medico_simples.disponivel(horario) is True

    def test_disponivel_retorna_false_quando_indisponivel(self, medico_simples):
        horario = "2025-10-27 17:00"
        assert medico_simples.disponivel(horario) is False

    def test_remover_horario_sucesso(self, medico_simples):
        horario = "2025-10-27 18:00"
        medico_simples.adicionar_horario(horario)
        
        medico_simples.remover_horario(horario)
        
        assert horario not in medico_simples.agenda
        assert len(medico_simples.agenda) == 0

    def test_remover_horario_inexistente_falha(self, medico_simples):
        horario_inexistente = "2025-10-27 19:00"
        
        with pytest.raises(ValueError, match="Não permitir remoção de horários inexistentes."):
            medico_simples.remover_horario(horario_inexistente)