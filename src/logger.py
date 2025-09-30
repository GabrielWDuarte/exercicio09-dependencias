"""
Sistema de logging estruturado para o aplicativo.
"""
import json
from datetime import datetime
from pathlib import Path
from typing import Optional
from src.models import EmailLog


class Logger:
    """Sistema de logging centralizado."""
    
    def __init__(self, log_dir: str = "logs"):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        self.email_log_file = self.log_dir / "email.log"
        self.app_log_file = self.log_dir / "app.log"

    def _write_log(self, level: str, message: str, file_path: Path) -> None:
        """Escreve uma entrada de log no arquivo especificado."""
        timestamp = datetime.now().isoformat()
        log_entry = f"{timestamp} - {level.upper()} - {message}\n"
        
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(log_entry)

    def info(self, message: str) -> None:
        """Registra uma mensagem de informação."""
        self._write_log("INFO", message, self.app_log_file)
        print(f"ℹ️  {message}")

    def warning(self, message: str) -> None:
        """Registra uma mensagem de aviso."""
        self._write_log("WARNING", message, self.app_log_file)
        print(f"⚠️  {message}")

    def error(self, message: str) -> None:
        """Registra uma mensagem de erro."""
        self._write_log("ERROR", message, self.app_log_file)
        print(f"❌ {message}")

    def salvar_log_email(self, email_log: EmailLog) -> None:
        """Salva um log específico de email."""
        log_entry = f"{email_log.timestamp.isoformat()} - {email_log.email_destinatario} - {email_log.mensagem}\n"
        
        with open(self.email_log_file, "a", encoding="utf-8") as f:
            f.write(log_entry)
