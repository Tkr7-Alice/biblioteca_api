from fastapi import APIRouter
from app.schemas.livro_schema import LivroCreate, LivroResponse
from app.services.livro_service import LivroService

router = APIRouter(prefix="/livros", tags=["Livros"])

# 📚 Criar livro
@router.post("/", response_model=LivroResponse)
def criar_livro(data: LivroCreate):
    return LivroService.criar_livro(data)

# 📚 Listar livros
@router.get("/", response_model=list[LivroResponse])
def listar_livros():
    return LivroService.listar_livros()

# 🔍 Buscar livro por código
@router.get("/{codigo}", response_model=LivroResponse)
def buscar_livro(codigo: str):
    return LivroService.buscar_livro(codigo)