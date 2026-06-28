import sqlite3
from models import Question
from config import DatabasePath

class DatabaseManager:
    """Gerencia operações com banco de dados"""

    @staticmethod
    def load_questions(database_path: str) -> List[Question]:
        """Carrega questões do banco de dados"""
        try:
            conn = sqlite3.connect(database_path)
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, numero, enunciado, alternativa_a, alternativa_b, 
                       alternativa_c, alternativa_d, fonte, gabarito 
                FROM questoes
            ''')
            rows = cursor.fetchall()
            conn.close()

            return [Question(*row) for row in rows]
        except sqlite3.Error as e:
            messagebox.showerror("Erro de Banco", f"Erro ao carregar questões: {e}")
            return []