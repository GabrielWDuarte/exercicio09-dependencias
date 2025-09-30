#!/bin/bash

echo "========================================"
echo "Sistema de Gerenciamento de Usuários"
echo "Instalação e Execução"
echo "========================================"
echo

echo "[1/4] Criando ambiente virtual..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERRO: Falha ao criar ambiente virtual"
    exit 1
fi

echo "[2/4] Ativando ambiente virtual..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERRO: Falha ao ativar ambiente virtual"
    exit 1
fi

echo "[3/4] Instalando dependências..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERRO: Falha ao instalar dependências"
    exit 1
fi

echo "[4/4] Executando demonstração..."
echo
python run_demo.py

echo
echo "========================================"
echo "Demonstração concluída!"
echo "Para executar a aplicação completa:"
echo "  python main.py"
echo "Para executar os testes:"
echo "  pytest"
echo "========================================"
