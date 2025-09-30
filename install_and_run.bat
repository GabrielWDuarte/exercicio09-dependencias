@echo off
echo ========================================
echo Sistema de Gerenciamento de Usuarios
echo Instalacao e Execucao
echo ========================================
echo.

echo [1/4] Criando ambiente virtual...
python -m venv venv
if errorlevel 1 (
    echo ERRO: Falha ao criar ambiente virtual
    pause
    exit /b 1
)

echo [2/4] Ativando ambiente virtual...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERRO: Falha ao ativar ambiente virtual
    pause
    exit /b 1
)

echo [3/4] Instalando dependencias...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERRO: Falha ao instalar dependencias
    pause
    exit /b 1
)

echo [4/4] Executando demonstracao...
echo.
python run_demo.py

echo.
echo ========================================
echo Demonstracao concluida!
echo Para executar a aplicacao completa:
echo   python main.py
echo Para executar os testes:
echo   pytest
echo ========================================
pause
