"""
Testes para os repositórios.
"""
import pytest
from src.repositories import UsuarioRepository
from src.models import Usuario


class TestUsuarioRepository:
    """Testes para o repositório de usuários."""
    
    def setup_method(self):
        """Configuração antes de cada teste."""
        self.repository = UsuarioRepository()

    def test_adicionar_usuario(self):
        """Testa adição de usuário ao repositório."""
        usuario = Usuario(nome="João Silva", email="joao@email.com")
        
        usuario_adicionado = self.repository.adicionar(usuario)
        
        assert usuario_adicionado.id == 1
        assert usuario_adicionado.nome == "João Silva"
        assert usuario_adicionado.email == "joao@email.com"
        assert len(self.repository.listar_todos()) == 1

    def test_buscar_usuario_por_id_existente(self):
        """Testa busca de usuário por ID existente."""
        usuario = Usuario(nome="João Silva", email="joao@email.com")
        self.repository.adicionar(usuario)
        
        usuario_encontrado = self.repository.buscar_por_id(1)
        
        assert usuario_encontrado is not None
        assert usuario_encontrado.nome == "João Silva"

    def test_buscar_usuario_por_id_inexistente(self):
        """Testa busca de usuário por ID inexistente."""
        usuario_encontrado = self.repository.buscar_por_id(999)
        
        assert usuario_encontrado is None

    def test_listar_todos_usuarios(self):
        """Testa listagem de todos os usuários."""
        usuario1 = Usuario(nome="João Silva", email="joao@email.com")
        usuario2 = Usuario(nome="Maria Santos", email="maria@email.com")
        
        self.repository.adicionar(usuario1)
        self.repository.adicionar(usuario2)
        
        usuarios = self.repository.listar_todos()
        
        assert len(usuarios) == 2
        assert usuarios[0].nome == "João Silva"
        assert usuarios[1].nome == "Maria Santos"

    def test_listar_usuarios_ativos(self):
        """Testa listagem apenas de usuários ativos."""
        usuario1 = Usuario(nome="João Silva", email="joao@email.com")
        usuario2 = Usuario(nome="Maria Santos", email="maria@email.com")
        usuario2.ativo = False
        
        self.repository.adicionar(usuario1)
        self.repository.adicionar(usuario2)
        
        usuarios_ativos = self.repository.listar_ativos()
        
        assert len(usuarios_ativos) == 1
        assert usuarios_ativos[0].nome == "João Silva"

    def test_desativar_usuario_existente(self):
        """Testa desativação de usuário existente."""
        usuario = Usuario(nome="João Silva", email="joao@email.com")
        self.repository.adicionar(usuario)
        
        sucesso = self.repository.desativar(1)
        
        assert sucesso is True
        usuario_desativado = self.repository.buscar_por_id(1)
        assert usuario_desativado.ativo is False

    def test_desativar_usuario_inexistente(self):
        """Testa desativação de usuário inexistente."""
        sucesso = self.repository.desativar(999)
        
        assert sucesso is False

    def test_contar_usuarios(self):
        """Testa contagem de usuários."""
        assert self.repository.contar_usuarios() == 0
        
        usuario1 = Usuario(nome="João Silva", email="joao@email.com")
        usuario2 = Usuario(nome="Maria Santos", email="maria@email.com")
        
        self.repository.adicionar(usuario1)
        assert self.repository.contar_usuarios() == 1
        
        self.repository.adicionar(usuario2)
        assert self.repository.contar_usuarios() == 2
