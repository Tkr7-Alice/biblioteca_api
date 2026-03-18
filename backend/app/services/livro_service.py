from fastapi import HTTPException
from app.repositories.livro_repository import LivroRepository
from app.schemas.livro_schema import LivroCreate, Livro

class LivroService:

    @staticmethod
    def criar_livro(data: LivroCreate):

        titulo = data.titulo.strip().title()
        autor = data.autor.strip().title()
        codigo = data.codigo.strip().upper()

        if LivroRepository.buscar_por_codigo(codigo):
            raise HTTPException(
                status_code=400,
                detail="Já existe um livro com esse código"
            )

        livro = Livro(
            titulo=titulo,
            autor=autor,
            codigo=codigo,
            status="disponivel"
        )

        return LivroRepository.salvar(livro)

    @staticmethod
    def listar_livros():
        return LivroRepository.listar()

    @staticmethod
    def buscar_livro(codigo: str):

        codigo = codigo.strip().upper()

        livro = LivroRepository.buscar_por_codigo(codigo)

        if not livro:
            raise HTTPException(
                status_code=404,
                detail="Livro não encontrado"
            )

        return livro
    
    @staticmethod
    def devolver_livro(codigo: str):

        codigo = codigo.strip().upper()

        livro = LivroRepository.buscar_por_codigo(codigo)

        if not livro:
            raise HTTPException(
                status_code=404,
                detail="Livro não encontrado"
            )

        # 🚫 regra: já disponível
        if livro.status == "disponivel":
            raise HTTPException(
                status_code=400,
                detail="Livro já está disponível"
            )

        livro.status = "disponivel"

        return {"message": "Livro devolvido com sucesso"}