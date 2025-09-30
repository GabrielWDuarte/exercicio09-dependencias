"""
Modelos de dados usando Pydantic para validação e serialização.
"""
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional
from datetime import datetime


class Usuario(BaseModel):
    """Modelo para representar um usuário do sistema."""
    model_config = ConfigDict(
        json_encoders={
            datetime: lambda v: v.isoformat()
        }
    )
    
    id: Optional[int] = Field(None, description="ID único do usuário")
    nome: str = Field(..., min_length=2, max_length=100, description="Nome do usuário")
    email: EmailStr = Field(..., description="Email válido do usuário")
    ativo: bool = Field(default=True, description="Status de ativação do usuário")
    data_criacao: datetime = Field(default_factory=datetime.now, description="Data de criação do usuário")


class UsuarioAPI(BaseModel):
    """Modelo para dados de usuário vindos da API externa."""
    id: int
    name: str
    email: str
    username: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None


class EmailLog(BaseModel):
    """Modelo para logs de email."""
    model_config = ConfigDict(
        json_encoders={
            datetime: lambda v: v.isoformat()
        }
    )
    
    timestamp: datetime = Field(default_factory=datetime.now)
    email_destinatario: str
    mensagem: str
    usuario_id: Optional[int] = None
