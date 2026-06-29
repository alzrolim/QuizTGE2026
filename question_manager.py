import random

from config import Config
from database import DatabaseManager
from models import Question


class QuestionManager:
    """Gerencia a seleção e preparação das questões."""

    def __init__(self):
        self.db_manager = DatabaseManager()

    def prepare_questions(self, total_questions: int) -> list[Question]:
        """Prepara questões misturadas de ambos os bancos."""

        specific_questions = self.db_manager.load_specific_questions()
        general_questions = self.db_manager.load_general_questions()

        random.shuffle(specific_questions)
        random.shuffle(general_questions)

        num_specific = int(
            total_questions * Config.SPECIFIC_QUESTIONS_RATIO
        )

        num_general = total_questions - num_specific

        selected_questions = (
            specific_questions[:num_specific]
            + general_questions[:num_general]
        )

        random.shuffle(selected_questions)

        return selected_questions