"""
Testes para os validadores.
"""
import pytest
from src.validators import InputValidator


class TestInputValidator:
    """Testes para o validador de entradas."""
    
    def test_validar_nome_valido(self):
        """Testa validação de nome válido."""
        valido, erro = InputValidator.validar_nome("João Silva")
        
        assert valido is True
        assert erro is None

    def test_validar_nome_muito_curto(self):
        """Testa validação de nome muito curto."""
        valido, erro = InputValidator.validar_nome("J")
        
        assert valido is False
        assert "pelo menos 2 caracteres" in erro

    def test_validar_nome_muito_longo(self):
        """Testa validação de nome muito longo."""
        nome_longo = "A" * 101
        valido, erro = InputValidator.validar_nome(nome_longo)
        
        assert valido is False
        assert "máximo 100 caracteres" in erro

    def test_validar_nome_com_caracteres_invalidos(self):
        """Testa validação de nome com caracteres inválidos."""
        valido, erro = InputValidator.validar_nome("João123")
        
        assert valido is False
        assert "apenas letras e espaços" in erro

    def test_validar_nome_vazio(self):
        """Testa validação de nome vazio."""
        valido, erro = InputValidator.validar_nome("")
        
        assert valido is False
        assert "pelo menos 2 caracteres" in erro

    def test_validar_nome_apenas_espacos(self):
        """Testa validação de nome com apenas espaços."""
        valido, erro = InputValidator.validar_nome("   ")
        
        assert valido is False
        assert "pelo menos 2 caracteres" in erro

    def test_validar_id_usuario_valido(self):
        """Testa validação de ID de usuário válido."""
        valido, id_int, erro = InputValidator.validar_id_usuario("123")
        
        assert valido is True
        assert id_int == 123
        assert erro is None

    def test_validar_id_usuario_invalido_nao_numero(self):
        """Testa validação de ID de usuário não numérico."""
        valido, id_int, erro = InputValidator.validar_id_usuario("abc")
        
        assert valido is False
        assert id_int is None
        assert "número válido" in erro

    def test_validar_id_usuario_negativo(self):
        """Testa validação de ID de usuário negativo."""
        valido, id_int, erro = InputValidator.validar_id_usuario("-1")
        
        assert valido is False
        assert id_int is None
        assert "número positivo" in erro

    def test_validar_id_usuario_zero(self):
        """Testa validação de ID de usuário zero."""
        valido, id_int, erro = InputValidator.validar_id_usuario("0")
        
        assert valido is False
        assert id_int is None
        assert "número positivo" in erro

    def test_validar_opcao_menu_valida(self):
        """Testa validação de opção de menu válida."""
        valido, erro = InputValidator.validar_opcao_menu("1")
        
        assert valido is True
        assert erro is None

    def test_validar_opcao_menu_invalida(self):
        """Testa validação de opção de menu inválida."""
        valido, erro = InputValidator.validar_opcao_menu("5")
        
        assert valido is False
        assert "Opção inválida" in erro

    def test_validar_opcao_menu_com_espacos(self):
        """Testa validação de opção de menu com espaços."""
        valido, erro = InputValidator.validar_opcao_menu("  2  ")
        
        assert valido is True
        assert erro is None
