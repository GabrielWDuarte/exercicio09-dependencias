"""
Interface de usuário para o sistema de gerenciamento de usuários.
"""
from colorama import init, Fore, Style
from src.services import UsuarioService, APIService
from src.validators import InputValidator
from src.logger import Logger


class UserInterface:
    """Interface de usuário principal."""
    
    def __init__(self, usuario_service: UsuarioService, api_service: APIService, logger: Logger):
        self.usuario_service = usuario_service
        self.api_service = api_service
        self.logger = logger
        init(autoreset=True)  # Inicializa colorama

    def _print_header(self, title: str) -> None:
        """Imprime um cabeçalho colorido."""
        print(f"\n{Fore.CYAN}{'='*50}")
        print(f"{Fore.CYAN}{title:^50}")
        print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}")

    def _print_success(self, message: str) -> None:
        """Imprime uma mensagem de sucesso."""
        print(f"{Fore.GREEN}✅ {message}{Style.RESET_ALL}")

    def _print_error(self, message: str) -> None:
        """Imprime uma mensagem de erro."""
        print(f"{Fore.RED}❌ {message}{Style.RESET_ALL}")

    def _print_warning(self, message: str) -> None:
        """Imprime uma mensagem de aviso."""
        print(f"{Fore.YELLOW}⚠️  {message}{Style.RESET_ALL}")

    def adicionar_usuario(self) -> None:
        """Interface para adicionar um novo usuário."""
        self._print_header("Adicionar Usuário")
        
        # Validar nome
        while True:
            nome = input("Digite o nome do usuário: ").strip()
            valido, erro = InputValidator.validar_nome(nome)
            if valido:
                break
            self._print_error(erro)

        # Validar email
        while True:
            email = input("Digite o email: ").strip()
            try:
                from pydantic import EmailStr
                EmailStr(email)  # Validação do Pydantic
                break
            except Exception:
                self._print_error("Email inválido. Digite um email válido.")

        try:
            usuario = self.usuario_service.criar_usuario(nome, email)
            self._print_success(f"Usuário {usuario.nome} adicionado com sucesso!")
            self.listar_usuarios()
        except Exception as e:
            self._print_error(f"Erro ao adicionar usuário: {e}")
            self.logger.error(f"Erro ao adicionar usuário: {e}")

    def listar_usuarios(self) -> None:
        """Interface para listar usuários."""
        self._print_header("Lista de Usuários")
        
        usuarios = self.usuario_service.listar_usuarios()
        
        if not usuarios:
            self._print_warning("Nenhum usuário cadastrado.")
            return

        for usuario in usuarios:
            status = f"{Fore.GREEN}Ativo{Style.RESET_ALL}" if usuario.ativo else f"{Fore.RED}Inativo{Style.RESET_ALL}"
            print(f"{Fore.BLUE}{usuario.id:3d}{Style.RESET_ALL}: {usuario.nome} ({usuario.email}) - {status}")

    def desativar_usuario(self) -> None:
        """Interface para desativar um usuário."""
        self._print_header("Desativar Usuário")
        
        # Validar ID
        while True:
            user_id_input = input("Digite o ID do usuário para desativar: ").strip()
            valido, user_id, erro = InputValidator.validar_id_usuario(user_id_input)
            if valido:
                break
            self._print_error(erro)

        sucesso = self.usuario_service.desativar_usuario(user_id)
        if sucesso:
            self._print_success(f"Usuário ID {user_id} desativado com sucesso!")
        else:
            self._print_error("Usuário não encontrado.")

    def buscar_usuario_api(self) -> None:
        """Interface para buscar usuário na API externa."""
        self._print_header("Buscar Usuário na API")
        
        # Validar ID
        while True:
            user_id_input = input("Digite o ID do usuário para buscar na API: ").strip()
            valido, user_id, erro = InputValidator.validar_id_usuario(user_id_input)
            if valido:
                break
            self._print_error(erro)

        print(f"Buscando usuário ID {user_id} na API...")
        usuario_api = self.api_service.buscar_usuario_por_id(user_id)
        
        if usuario_api:
            self._print_success(f"Usuário encontrado na API: {usuario_api.name} ({usuario_api.email})")
            if usuario_api.phone:
                print(f"Telefone: {usuario_api.phone}")
            if usuario_api.website:
                print(f"Website: {usuario_api.website}")
        else:
            self._print_error("Usuário não encontrado na API.")

    def exibir_menu(self) -> None:
        """Exibe o menu principal."""
        self._print_header("Sistema de Gerenciamento de Usuários")
        print(f"{Fore.YELLOW}1{Style.RESET_ALL} - Adicionar usuário")
        print(f"{Fore.YELLOW}2{Style.RESET_ALL} - Listar usuários")
        print(f"{Fore.YELLOW}3{Style.RESET_ALL} - Desativar usuário")
        print(f"{Fore.YELLOW}4{Style.RESET_ALL} - Buscar usuário na API")
        print(f"{Fore.YELLOW}0{Style.RESET_ALL} - Sair")

    def executar(self) -> None:
        """Loop principal da aplicação."""
        self.logger.info("Sistema iniciado")
        
        while True:
            self.exibir_menu()
            
            opcao = input(f"\n{Fore.CYAN}Escolha uma opção: {Style.RESET_ALL}").strip()
            
            valido, erro = InputValidator.validar_opcao_menu(opcao)
            if not valido:
                self._print_error(erro)
                continue

            if opcao == "1":
                self.adicionar_usuario()
            elif opcao == "2":
                self.listar_usuarios()
            elif opcao == "3":
                self.desativar_usuario()
            elif opcao == "4":
                self.buscar_usuario_api()
            elif opcao == "0":
                self._print_success("Saindo do sistema...")
                self.logger.info("Sistema finalizado")
                break

            input(f"\n{Fore.CYAN}Pressione Enter para continuar...{Style.RESET_ALL}")
