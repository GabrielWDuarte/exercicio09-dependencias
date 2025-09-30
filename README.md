# Sistema de Gerenciamento de Usuários - Refatorado

**Autores:** Gabriel Duarte e Gabriel de Oliveira

Este projeto é uma refatoração completa do código original de gerenciamento de usuários, aplicando princípios de Clean Code e SOLID para reduzir dependências e melhorar a organização do código.

## 🚀 Principais Melhorias Implementadas

### 1. **Arquitetura em Camadas**
- **Models** (`src/models.py`): Modelos de dados com validação usando Pydantic
- **Repositories** (`src/repositories.py`): Camada de acesso a dados
- **Services** (`src/services.py`): Lógica de negócio
- **UI** (`src/ui.py`): Interface de usuário
- **Validators** (`src/validators.py`): Validações customizadas

### 2. **Redução de Dependências**
- **Antes**: Código monolítico com todas as responsabilidades misturadas
- **Depois**: Separação clara de responsabilidades com injeção de dependências

### 3. **Bibliotecas Externas Utilizadas**
- **Pydantic**: Validação e serialização de dados
- **Requests**: Comunicação com APIs externas
- **Colorama**: Interface colorida no terminal
- **Pytest**: Framework de testes

### 4. **Princípios SOLID Aplicados**

#### Single Responsibility Principle (SRP)
- Cada classe tem uma única responsabilidade
- `UsuarioRepository`: Apenas operações de persistência
- `UsuarioService`: Apenas lógica de negócio
- `Logger`: Apenas logging

#### Open/Closed Principle (OCP)
- Fácil de estender sem modificar código existente
- Novos tipos de repositório podem ser adicionados
- Novos serviços podem ser criados

#### Liskov Substitution Principle (LSP)
- Interfaces bem definidas permitem substituição
- Repositórios podem ser substituídos por implementações diferentes

#### Interface Segregation Principle (ISP)
- Interfaces específicas para cada necessidade
- Clientes não dependem de métodos que não usam

#### Dependency Inversion Principle (DIP)
- Dependências são injetadas, não criadas internamente
- Facilita testes e manutenção

## 📁 Estrutura do Projeto

```
exercicio09-dependencias/
├── src/
│   ├── __init__.py
│   ├── models.py          # Modelos de dados (Pydantic)
│   ├── repositories.py    # Camada de acesso a dados
│   ├── services.py        # Lógica de negócio
│   ├── logger.py          # Sistema de logging
│   ├── validators.py      # Validações customizadas
│   └── ui.py             # Interface de usuário
├── tests/
│   ├── __init__.py
│   ├── test_models.py
│   ├── test_repositories.py
│   ├── test_services.py
│   └── test_validators.py
├── logs/                  # Diretório de logs (criado automaticamente)
├── main.py               # Ponto de entrada da aplicação
├── requirements.txt      # Dependências do projeto
├── pytest.ini           # Configuração do pytest
└── README.md            # Este arquivo
```

## 🛠️ Instalação e Execução

### Pré-requisitos
- Python 3.8 ou superior
- pip (gerenciador de pacotes)

### 1. Clone o repositório
```bash
git clone <url-do-repositorio>
cd exercicio09-dependencias
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Execute a aplicação
```bash
python main.py
```

### 4. Execute os testes
```bash
pytest
```

## 🎯 Funcionalidades

### Menu Principal
1. **Adicionar usuário** - Cria novo usuário com validação completa
2. **Listar usuários** - Mostra todos os usuários cadastrados
3. **Desativar usuário** - Desativa usuário por ID
4. **Buscar usuário na API** - Consulta API externa (JSONPlaceholder)
5. **Sair** - Encerra a aplicação

### Validações Implementadas
- **Nome**: Mínimo 2 caracteres, máximo 100, apenas letras e espaços
- **Email**: Validação completa usando Pydantic
- **ID**: Números positivos inteiros
- **Opções de menu**: Validação de entrada

### Sistema de Logging
- **Logs de aplicação**: `logs/app.log`
- **Logs de email**: `logs/email.log`
- **Níveis**: INFO, WARNING, ERROR
- **Formato**: Timestamp + Nível + Mensagem

## 🧪 Testes

O projeto inclui testes unitários abrangentes:

```bash
# Executar todos os testes
pytest

# Executar com cobertura
pytest --cov=src

# Executar testes específicos
pytest tests/test_models.py
```

### Cobertura de Testes
- **Models**: Validação de dados e serialização
- **Repositories**: Operações CRUD
- **Services**: Lógica de negócio
- **Validators**: Validações de entrada

## 📊 Comparação: Antes vs Depois

| Aspecto | Código Original | Código Refatorado |
|---------|----------------|-------------------|
| **Arquitetura** | Monolítica | Em camadas |
| **Responsabilidades** | Misturadas | Separadas |
| **Testabilidade** | Difícil | Fácil |
| **Manutenibilidade** | Baixa | Alta |
| **Extensibilidade** | Limitada | Alta |
| **Validação** | Básica | Robusta (Pydantic) |
| **Logging** | Simples | Estruturado |
| **Tratamento de Erros** | Básico | Abrangente |

## 🔧 Tecnologias Utilizadas

- **Python 3.8+**: Linguagem principal
- **Pydantic**: Validação e serialização de dados
- **Requests**: Comunicação HTTP
- **Colorama**: Interface colorida
- **Pytest**: Framework de testes
- **JSONPlaceholder**: API externa para testes

## 📝 Exemplo de Uso

```python
# Criação de usuário com validação automática
usuario = Usuario(
    nome="João Silva",
    email="joao@email.com"
)

# Busca na API externa
api_service = APIService(logger)
usuario_api = api_service.buscar_usuario_por_id(1)

# Logging estruturado
logger.info("Operação realizada com sucesso")
```

## 🎨 Interface Melhorada

- **Cores**: Interface colorida para melhor experiência
- **Validação em tempo real**: Feedback imediato ao usuário
- **Mensagens claras**: Indicadores visuais de sucesso/erro
- **Menu intuitivo**: Navegação simplificada

## 🚀 Próximos Passos

1. **Persistência**: Adicionar banco de dados real
2. **API REST**: Criar endpoints HTTP
3. **Autenticação**: Sistema de login
4. **Docker**: Containerização
5. **CI/CD**: Pipeline de integração contínua

## 👥 Autores

- **Gabriel Duarte** - Desenvolvimento e refatoração
- **Gabriel de Oliveira** - Desenvolvimento e refatoração

## 📄 Licença

Este projeto é parte de um exercício acadêmico sobre Clean Code e princípios SOLID.

---

**Desenvolvido por Gabriel Duarte e Gabriel de Oliveira com foco em qualidade de código, testabilidade e manutenibilidade.**
