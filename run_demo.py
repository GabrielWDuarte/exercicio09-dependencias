#!/usr/bin/env python3
"""
Script de demonstração do Sistema de Gerenciamento de Usuários Refatorado.

Autores: Gabriel Duarte e Gabriel de Oliveira

Este script demonstra as principais funcionalidades do sistema refatorado,
mostrando a diferença entre o código original e a versão refatorada.
"""
import sys
import os
from pathlib import Path

# Adiciona o diretório src ao path para importações
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.repositories import UsuarioRepository
from src.services import UsuarioService, APIService
from src.logger import Logger
from src.models import Usuario


def demonstrar_refatoracao():
    """Demonstra as melhorias implementadas na refatoração."""
    print("🚀 DEMONSTRAÇÃO DO SISTEMA REFATORADO")
    print("=" * 50)
    
    # Inicialização das dependências
    logger = Logger()
    repository = UsuarioRepository()
    usuario_service = UsuarioService(repository, logger)
    api_service = APIService(logger)
    
    print("\n📋 1. CRIANDO USUÁRIOS COM VALIDAÇÃO AUTOMÁTICA")
    print("-" * 50)
    
    # Criar usuários válidos
    try:
        usuario1 = usuario_service.criar_usuario("João Silva", "joao@email.com")
        print(f"✅ Usuário criado: {usuario1.nome}")
        
        usuario2 = usuario_service.criar_usuario("Maria Santos", "maria@email.com")
        print(f"✅ Usuário criado: {usuario2.nome}")
    except Exception as e:
        print(f"❌ Erro ao criar usuário: {e}")
    
    print("\n📋 2. LISTANDO USUÁRIOS")
    print("-" * 50)
    usuarios = usuario_service.listar_usuarios()
    for usuario in usuarios:
        status = "Ativo" if usuario.ativo else "Inativo"
        print(f"ID {usuario.id}: {usuario.nome} ({usuario.email}) - {status}")
    
    print("\n📋 3. TESTANDO VALIDAÇÃO DE DADOS")
    print("-" * 50)
    
    # Tentar criar usuário com email inválido
    try:
        usuario_invalido = Usuario(nome="Teste", email="email-invalido")
    except Exception as e:
        print(f"❌ Validação funcionando: {e}")
    
    print("\n📋 4. TESTANDO BUSCA NA API EXTERNA")
    print("-" * 50)
    
    # Buscar usuário na API (simulada)
    usuario_api = api_service.buscar_usuario_por_id(1)
    if usuario_api:
        print(f"✅ Usuário encontrado na API: {usuario_api.name}")
    else:
        print("ℹ️  API não disponível (simulação)")
    
    print("\n📋 5. TESTANDO DESATIVAÇÃO DE USUÁRIO")
    print("-" * 50)
    
    sucesso = usuario_service.desativar_usuario(1)
    if sucesso:
        print("✅ Usuário desativado com sucesso")
    
    print("\n📋 6. LISTANDO USUÁRIOS APÓS DESATIVAÇÃO")
    print("-" * 50)
    usuarios = usuario_service.listar_usuarios()
    for usuario in usuarios:
        status = "Ativo" if usuario.ativo else "Inativo"
        print(f"ID {usuario.id}: {usuario.nome} ({usuario.email}) - {status}")
    
    print("\n🎉 DEMONSTRAÇÃO CONCLUÍDA!")
    print("=" * 50)
    print("Principais melhorias demonstradas:")
    print("✅ Separação de responsabilidades")
    print("✅ Validação automática de dados")
    print("✅ Sistema de logging estruturado")
    print("✅ Tratamento de erros robusto")
    print("✅ Código testável e manutenível")
    
    print(f"\n📁 Logs salvos em: {logger.log_dir}")
    print("📖 Execute 'python main.py' para usar a interface completa")


if __name__ == "__main__":
    demonstrar_refatoracao()
