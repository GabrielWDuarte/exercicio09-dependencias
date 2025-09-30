"""
Testes para os modelos de dados.
"""
import pytest
from datetime import datetime
from src.models import Usuario, UsuarioAPI, EmailLog


class TestUsuario:
    """Testes para o modelo Usuario."""
    
    def test_criar_usuario_valido(self):
        """Testa criação de usuário com dados válidos."""
        usuario = Usuario(
            id=1,
            nome="João Silva",
            email="joao@email.com"
        )
        
        assert usuario.id == 1
        assert usuario.nome == "João Silva"
        assert usuario.email == "joao@email.com"
        assert usuario.ativo is True
        assert isinstance(usuario.data_criacao, datetime)

    def test_criar_usuario_email_invalido(self):
        """Testa criação de usuário com email inválido."""
        with pytest.raises(ValueError):
            Usuario(
                id=1,
                nome="João Silva",
                email="email-invalido"
            )

    def test_criar_usuario_nome_muito_curto(self):
        """Testa criação de usuário com nome muito curto."""
        with pytest.raises(ValueError):
            Usuario(
                id=1,
                nome="J",
                email="joao@email.com"
            )

    def test_criar_usuario_nome_muito_longo(self):
        """Testa criação de usuário com nome muito longo."""
        with pytest.raises(ValueError):
            Usuario(
                id=1,
                nome="A" * 101,
                email="joao@email.com"
            )


class TestUsuarioAPI:
    """Testes para o modelo UsuarioAPI."""
    
    def test_criar_usuario_api_valido(self):
        """Testa criação de usuário da API com dados válidos."""
        dados = {
            "id": 1,
            "name": "João Silva",
            "email": "joao@email.com",
            "username": "joaosilva",
            "phone": "123456789",
            "website": "joao.com"
        }
        
        usuario_api = UsuarioAPI(**dados)
        
        assert usuario_api.id == 1
        assert usuario_api.name == "João Silva"
        assert usuario_api.email == "joao@email.com"
        assert usuario_api.username == "joaosilva"
        assert usuario_api.phone == "123456789"
        assert usuario_api.website == "joao.com"

    def test_criar_usuario_api_campos_opcionais(self):
        """Testa criação de usuário da API sem campos opcionais."""
        dados = {
            "id": 1,
            "name": "João Silva",
            "email": "joao@email.com"
        }
        
        usuario_api = UsuarioAPI(**dados)
        
        assert usuario_api.id == 1
        assert usuario_api.name == "João Silva"
        assert usuario_api.email == "joao@email.com"
        assert usuario_api.username is None
        assert usuario_api.phone is None
        assert usuario_api.website is None


class TestEmailLog:
    """Testes para o modelo EmailLog."""
    
    def test_criar_email_log_valido(self):
        """Testa criação de log de email com dados válidos."""
        email_log = EmailLog(
            email_destinatario="joao@email.com",
            mensagem="Bem-vindo!",
            usuario_id=1
        )
        
        assert email_log.email_destinatario == "joao@email.com"
        assert email_log.mensagem == "Bem-vindo!"
        assert email_log.usuario_id == 1
        assert isinstance(email_log.timestamp, datetime)
