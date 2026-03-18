from fastapi import APIRouter
from app.schemas.emprestimo_schema import EmprestimoCreate
from app.services.emprestimo_service import EmprestimoService
from app.services.livro_service import LivroService

router = APIRouter(prefix="/emprestimos", tags=["Empréstimos"])

# 📥 emprestar livro
@router.post("/")
def emprestar(data: EmprestimoCreate):
    return EmprestimoService.emprestar_livro(data)

# 🔁 devolução
@router.patch("/devolucao/{codigo}")
def devolver(codigo: str):
    return LivroService.devolver_livro(codigo)