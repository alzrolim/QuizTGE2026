import sqlite3

from config import DatabasePath
from models import Question


class DatabaseManager:
    """Gerencia operações com os bancos de dados."""

    @staticmethod
    def load_questions(database_path: str, tipo_banco: str) -> list[Question]:
        """Carrega questões de um banco SQLite."""

        try:
            conn = sqlite3.connect(database_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM questoes")
            rows = cursor.fetchall()

            questions = []

            for row in rows:
                columns = row.keys()

                numero = (
                    row["numero"]
                    if "numero" in columns
                    else row["numero_sequencial"]
                )

                question = Question(
                    id=row["id"],
                    numero=numero,
                    enunciado=row["enunciado"],
                    alternativa_a=row["alternativa_a"],
                    alternativa_b=row["alternativa_b"],
                    alternativa_c=row["alternativa_c"],
                    alternativa_d=row["alternativa_d"],
                    fonte=row["fonte"],
                    gabarito=row["gabarito"],
                    codigo=row["codigo"] if "codigo" in columns else "",
                    dificuldade=row["dificuldade"] if "dificuldade" in columns else "",
                    tipo_banco=tipo_banco
                )

                questions.append(question)

            conn.close()
            return questions

        except sqlite3.Error as erro:
            raise RuntimeError(
                f"Erro ao carregar questões do banco {database_path}: {erro}"
            )

    @staticmethod
    def load_specific_questions() -> list[Question]:
        """Carrega questões específicas."""

        return DatabaseManager.load_questions(
            DatabasePath.SPECIFIC_QUESTIONS,
            "Específica"
        )

    @staticmethod
    def load_general_questions() -> list[Question]:
        """Carrega questões gerais."""

        return DatabaseManager.load_questions(
            DatabasePath.GENERAL_QUESTIONS,
            "Geral"
        )