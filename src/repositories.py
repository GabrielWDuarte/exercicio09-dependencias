"""
Repositório para gerenciamento de dados dos usuários.
Separação clara entre lógica de negócio e persistência de dados.
"""
from typing import List, Optional
from src.models import Usuario


class UsuarioRepository:
    """Repositório para operações de CRUD de usuários."""
    
    def __init__(self):
        self._usuarios: List[Usuario] = []
        self._next_id = 1

    def adicionar(self, usuario: Usuario) -> Usuario:
        """Adiciona um novo usuário ao repositório."""
        usuario.id = self._next_id
        self._next_id += 1
        self._usuarios.append(usuario)
        return usuario

    def buscar_por_id(self, usuario_id: int) -> Optional[Usuario]:
        """Busca um usuário pelo ID."""
        for usuario in self._usuarios:
            if usuario.id == usuario_id:
                return usuario
        return None

    def listar_todos(self) -> List[Usuario]:
        """Retorna todos os usuários."""
        return self._usuarios.copy()

    def listar_ativos(self) -> List[Usuario]:
        """Retorna apenas usuários ativos."""
        return [u for u in self._usuarios if u.ativo]

    def desativar(self, usuario_id: int) -> bool:
        """Desativa um usuário pelo ID."""
        usuario = self.buscar_por_id(usuario_id)
        if usuario:
            usuario.ativo = False
            return True
        return False

    def contar_usuarios(self) -> int:
        """Retorna o número total de usuários."""
        return len(self._usuarios)
