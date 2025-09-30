"""
Testes para os serviços.
"""
import pytest
from unittest.mock import Mock, patch
from src.services import UsuarioService, APIService
from src.models import Usuario, UsuarioAPI


class TestUsuarioService:
    """Testes para o serviço de usuários."""
    
    def setup_method(self):
        """Configuração antes de cada teste."""
        self.mock_repository = Mock()
        self.mock_logger = Mock()
        self.service = UsuarioService(self.mock_repository, self.mock_logger)

    def test_criar_usuario_sucesso(self):
        """Testa criação de usuário com sucesso."""
        # Arrange
        nome = "João Silva"
        email = "joao@email.com"
        usuario_esperado = Usuario(nome=nome, email=email)
        self.mock_repository.adicionar.return_value = usuario_esperado

        # Act
        resultado = self.service.criar_usuario(nome, email)

        # Assert
        assert resultado.nome == nome
        assert resultado.email == email
        self.mock_repository.adicionar.assert_called_once()
        self.mock_logger.info.assert_called()

    def test_listar_usuarios(self):
        """Testa listagem de usuários."""
        # Arrange
        usuarios_esperados = [
            Usuario(nome="João Silva", email="joao@email.com"),
            Usuario(nome="Maria Santos", email="maria@email.com")
        ]
        self.mock_repository.listar_todos.return_value = usuarios_esperados

        # Act
        resultado = self.service.listar_usuarios()

        # Assert
        assert len(resultado) == 2
        assert resultado[0].nome == "João Silva"
        assert resultado[1].nome == "Maria Santos"
        self.mock_repository.listar_todos.assert_called_once()

    def test_desativar_usuario_sucesso(self):
        """Testa desativação de usuário com sucesso."""
        # Arrange
        usuario_id = 1
        self.mock_repository.desativar.return_value = True
        usuario_mock = Mock()
        usuario_mock.nome = "João Silva"
        self.mock_repository.buscar_por_id.return_value = usuario_mock

        # Act
        resultado = self.service.desativar_usuario(usuario_id)

        # Assert
        assert resultado is True
        self.mock_repository.desativar.assert_called_once_with(usuario_id)
        self.mock_logger.info.assert_called()

    def test_desativar_usuario_inexistente(self):
        """Testa desativação de usuário inexistente."""
        # Arrange
        usuario_id = 999
        self.mock_repository.desativar.return_value = False

        # Act
        resultado = self.service.desativar_usuario(usuario_id)

        # Assert
        assert resultado is False
        self.mock_repository.desativar.assert_called_once_with(usuario_id)
        self.mock_logger.warning.assert_called()


class TestAPIService:
    """Testes para o serviço de API."""
    
    def setup_method(self):
        """Configuração antes de cada teste."""
        self.mock_logger = Mock()
        self.service = APIService(self.mock_logger)

    @patch('src.services.requests.get')
    def test_buscar_usuario_por_id_sucesso(self, mock_get):
        """Testa busca de usuário na API com sucesso."""
        # Arrange
        user_id = 1
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "id": 1,
            "name": "João Silva",
            "email": "joao@email.com",
            "username": "joaosilva",
            "phone": "123456789",
            "website": "joao.com"
        }
        mock_get.return_value = mock_response

        # Act
        resultado = self.service.buscar_usuario_por_id(user_id)

        # Assert
        assert resultado is not None
        assert isinstance(resultado, UsuarioAPI)
        assert resultado.name == "João Silva"
        assert resultado.email == "joao@email.com"
        mock_get.assert_called_once_with(f"{self.service.base_url}/users/{user_id}", timeout=5)
        self.mock_logger.info.assert_called()

    @patch('src.services.requests.get')
    def test_buscar_usuario_por_id_nao_encontrado(self, mock_get):
        """Testa busca de usuário na API quando não encontrado."""
        # Arrange
        user_id = 999
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = Exception("Not Found")
        mock_get.return_value = mock_response

        # Act
        resultado = self.service.buscar_usuario_por_id(user_id)

        # Assert
        assert resultado is None
        self.mock_logger.error.assert_called()

    @patch('src.services.requests.get')
    def test_buscar_usuario_por_id_erro_rede(self, mock_get):
        """Testa busca de usuário na API com erro de rede."""
        # Arrange
        user_id = 1
        mock_get.side_effect = Exception("Connection error")

        # Act
        resultado = self.service.buscar_usuario_por_id(user_id)

        # Assert
        assert resultado is None
        self.mock_logger.error.assert_called()
