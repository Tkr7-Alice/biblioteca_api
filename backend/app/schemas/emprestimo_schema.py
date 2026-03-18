from pydantic import BaseModel
from datetime import date

class EmprestimoCreate(BaseModel):
    codigo_livro: str
    nome_leitor: str
    data_emprestimo: date