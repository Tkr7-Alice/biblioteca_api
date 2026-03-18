from app.db.database import emprestimos_db

class EmprestimoRepository:

    @staticmethod
    def salvar(emprestimo):
        emprestimos_db.append(emprestimo)
        return emprestimo