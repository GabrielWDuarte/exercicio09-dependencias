"""
Validações customizadas para dados de entrada.
"""
import re
from typing import Optional


class InputValidator:
    """Classe para validação de entradas do usuário."""
    
    @staticmethod
    def validar_nome(nome: str) -> tuple[bool, Optional[str]]:
        """Valida se o nome é válido."""
        if not nome or len(nome.strip()) < 2:
            return False, "Nome deve ter pelo menos 2 caracteres"
        
        if len(nome.strip()) > 100:
            return False, "Nome deve ter no máximo 100 caracteres"
        
        if not re.match(r"^[a-zA-ZÀ-ÿ\s]+$", nome.strip()):
            return False, "Nome deve conter apenas letras e espaços"
        
        return True, None

    @staticmethod
    def validar_id_usuario(usuario_id: str) -> tuple[bool, Optional[int], Optional[str]]:
        """Valida se o ID do usuário é válido."""
        try:
            id_int = int(usuario_id.strip())
            if id_int <= 0:
                return False, None, "ID deve ser um número positivo"
            return True, id_int, None
        except ValueError:
            return False, None, "ID deve ser um número válido"

    @staticmethod
    def validar_opcao_menu(opcao: str) -> tuple[bool, Optional[str]]:
        """Valida se a opção do menu é válida."""
        opcoes_validas = ["0", "1", "2", "3", "4"]
        if opcao.strip() not in opcoes_validas:
            return False, f"Opção inválida. Escolha entre: {', '.join(opcoes_validas)}"
        return True, None
