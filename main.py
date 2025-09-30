"""
Aplicação principal do Sistema de Gerenciamento de Usuários Refatorado.

Autores: Gabriel Duarte e Gabriel de Oliveira

Este módulo demonstra a aplicação dos princípios SOLID e Clean Code:
- Single Responsibility: Cada classe tem uma responsabilidade específica
- Open/Closed: Fácil de estender sem modificar código existente
- Liskov Substitution: Interfaces bem definidas
- Interface Segregation: Interfaces específicas para cada necessidade
- Dependency Inversion: Dependências injetadas, não criadas internamente
"""
from src.repositories import UsuarioRepository
from src.services import UsuarioService, APIService
from src.logger import Logger
from src.ui import UserInterface


def main():
    """Função principal que inicializa e executa a aplicação."""
    # Inicialização das dependências (Dependency Injection)
    logger = Logger()
    usuario_repository = UsuarioRepository()
    usuario_service = UsuarioService(usuario_repository, logger)
    api_service = APIService(logger)
    
    # Criação da interface de usuário
    ui = UserInterface(usuario_service, api_service, logger)
    
    # Execução da aplicação
    try:
        ui.executar()
    except KeyboardInterrupt:
        logger.info("Aplicação interrompida pelo usuário")
    except Exception as e:
        logger.error(f"Erro inesperado na aplicação: {e}")
        raise


if __name__ == "__main__":
    main()
