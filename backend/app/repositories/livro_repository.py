from app.db.database import livros_db
from app.schemas.livro_schema import Livro

livros_db = []

class LivroRepository:

    @staticmethod
    def salvar(livro: Livro):
        livros_db.append(livro)
        return livro

    @staticmethod
    def buscar_por_codigo(codigo: str):
        for livro in livros_db:
            if livro.codigo == codigo:
                return livro
        return None

    @staticmethod
    def listar():
        return livros_db