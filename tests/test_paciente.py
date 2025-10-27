import pytest
from src.paciente import Paciente

def test_criacao_paciente_valido():
    p = Paciente("Maria", "12345678901")
    assert p.nome == "Maria"
    assert p.cpf == "12345678901"
    assert p.ativo is True

def test_paciente_inativo_por_default():
    p = Paciente("João", "98765432109", ativo=False)
    assert p.ativo is False

def test_cpf_com_menos_de_11_digitos_falha():
    with pytest.raises(ValueError, match="cpf deve conter 11 digitos numericos"):
        Paciente("Carlos", "12345")

def test_cpf_com_mais_de_11_digitos_falha():
    with pytest.raises(ValueError, match="cpf deve conter 11 digitos numericos"):
        Paciente("Ana", "1234567890123")

def test_cpf_nao_numerico_falha():
    with pytest.raises(ValueError, match="cpf deve conter 11 digitos numericos"):
        Paciente("Pedro", "1234567890A")