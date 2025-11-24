from datetime import timedelta, date

class Emprestimo:

    multa_por_dia = 2.50

    def __init__(self, livro, Usuario, data_emprestimo, dias_para_entrega=7):
        self.livro = livro
        self.usuario = Usuario
        self.data_emprestimo = data_emprestimo
        self.data_emprestimo = data_emprestimo

        self.data_prevista = data_emprestimo + timedelta(days=dias_para_entrega)
        self.data_devolucao = None

        def devolver(self, data_devolucao: date):
            self.data_devolucao = data_devolucao
            self.livro.disponivel = True
            return self.calcular_multa()

        def calcular_multa(self):
            if self.data_devolucao is None:
                return 0
            
            atraso = (self.data_devolucao - self.data_prevista).days

            if atraso > 0:
                return atraso * self.multa_por_dia
            return 0
        
        def __str__(self):
            return (
                f"Livro: {self.livro.titulo} | Usuario: {self.usuario.nome}\n"
                f"Data Emprestimo: {self.data_emprestimo} | "
                f"Data prevista: {self.data_prevista} |"
                f"Devolução: {self.data_devolucao if self.data_devolucao else 'ainda nao devolvido'}"
            )