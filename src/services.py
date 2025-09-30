"""
Serviços de negócio para operações com usuários.
Contém a lógica de negócio separada da interface e persistência.
"""
import requests
from typing import Optional
from src.models import Usuario, UsuarioAPI, EmailLog
from src.repositories import UsuarioRepository
from src.logger import Logger


class UsuarioService:
    """Serviço principal para operações com usuários."""
    
    def __init__(self, repository: UsuarioRepository, logger: Logger):
        self.repository = repository
        self.logger = logger

    def criar_usuario(self, nome: str, email: str) -> Usuario:
        """Cria um novo usuário e envia email de boas-vindas."""
        usuario = Usuario(nome=nome, email=email)
        usuario_criado = self.repository.adicionar(usuario)
        
        # Enviar email de boas-vindas
        self._enviar_email_boas_vindas(usuario_criado)
        
        self.logger.info(f"Usuário criado: {usuario_criado.nome} ({usuario_criado.email})")
        return usuario_criado

    def listar_usuarios(self) -> list[Usuario]:
        """Lista todos os usuários."""
        return self.repository.listar_todos()

    def desativar_usuario(self, usuario_id: int) -> bool:
        """Desativa um usuário pelo ID."""
        sucesso = self.repository.desativar(usuario_id)
        if sucesso:
            usuario = self.repository.buscar_por_id(usuario_id)
            self.logger.info(f"Usuário desativado: {usuario.nome}")
        else:
            self.logger.warning(f"Tentativa de desativar usuário inexistente: ID {usuario_id}")
        return sucesso

    def _enviar_email_boas_vindas(self, usuario: Usuario) -> None:
        """Envia email de boas-vindas para o usuário."""
        mensagem = f"Olá {usuario.nome}, bem-vindo ao sistema!"
        
        # Simular envio de email
        self.logger.info(f"[EMAIL SIMULADO] Enviando para {usuario.email}: {mensagem}")
        
        # Salvar log do email
        email_log = EmailLog(
            email_destinatario=usuario.email,
            mensagem=mensagem,
            usuario_id=usuario.id
        )
        self.logger.salvar_log_email(email_log)


class APIService:
    """Serviço para integração com APIs externas."""
    
    def __init__(self, logger: Logger):
        self.logger = logger
        self.base_url = "https://jsonplaceholder.typicode.com"

    def buscar_usuario_por_id(self, user_id: int) -> Optional[UsuarioAPI]:
        """Busca um usuário na API externa pelo ID."""
        try:
            response = requests.get(f"{self.base_url}/users/{user_id}", timeout=5)
            response.raise_for_status()
            
            dados = response.json()
            usuario_api = UsuarioAPI(**dados)
            
            self.logger.info(f"Usuário encontrado na API: {usuario_api.name} ({usuario_api.email})")
            return usuario_api
            
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Erro ao buscar usuário na API: {e}")
            return None
        except Exception as e:
            self.logger.error(f"Erro inesperado ao processar dados da API: {e}")
            return None
