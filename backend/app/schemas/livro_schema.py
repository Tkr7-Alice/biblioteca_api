from pydantic import BaseModel
from typing import Optional

class LivroCreate(BaseModel):
    titulo: str
    autor: str
    codigo: str

class LivroResponse(BaseModel):
    titulo: str
    autor: str
    codigo: str
    status: str

class Livro(LivroResponse):
    pass