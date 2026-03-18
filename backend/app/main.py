from fastapi import FastAPI

from app.api.v1.routes import livro_routes
from app.api.v1.routes import livro_routes, emprestimo_routes

app = FastAPI(
    title="Biblioteca Fácil API",
    description="API para gerenciamento de biblioteca comunitária",
    version="1.0.0"
)


app.include_router(livro_routes.router)
app.include_router(emprestimo_routes.router)