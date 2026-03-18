from fastapi import HTTPException
from app.repositories.livro_repository import LivroRepository
from app.repositories.emprestimo_repository import EmprestimoRepository
from app.schemas.emprestimo_schema import EmprestimoCreate

class EmprestimoService:

    @staticmethod
    def emprestar_livro(data: EmprestimoCreate):

        codigo = data.codigo_livro.strip().upper()

        livro = LivroRepository.buscar_por_codigo(codigo)

        if not livro:
            raise HTTPException(
                status_code=404,
                detail="Livro não encontrado"
            )

        # 🚫 regra: já emprestado
        if livro.status == "emprestado":
            raise HTTPException(
                status_code=400,
                detail="Livro já está emprestado"
            )

        # 🔄 mudar status
        livro.status = "emprestado"

        emprestimo = {
            "codigo_livro": codigo,
            "nome_leitor": data.nome_leitor.strip().title(),
            "data_emprestimo": data.data_emprestimo
        }

        return EmprestimoRepository.salvar(emprestimo)