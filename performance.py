from enum import Enum
from typing import Tuple
from config import Config

class PerformanceLevel(Enum):
    """Níveis de desempenho do usuário"""
    EXCELLENT = "excellent"
    GOOD = "good"
    NEEDS_IMPROVEMENT = "needs_improvement"

class PerformanceEvaluator:
        """Avalia o desempenho do usuário"""

        @staticmethod
        def evaluate_performance(correct_answers: int, total_questions: int) -> Tuple[float, PerformanceLevel, str]:
            """Avalia o desempenho e retorna percentual, nível e mensagem"""
            percentage = (correct_answers / total_questions) * 100

            if percentage >= Config.EXCELLENT_THRESHOLD:
                level = PerformanceLevel.EXCELLENT
                message = "🎉 Parabéns! Excelente desempenho!"
            elif percentage >= Config.GOOD_THRESHOLD:
                level = PerformanceLevel.GOOD
                message = "👍 Bom trabalho! Continue estudando!"
            else:
                level = PerformanceLevel.NEEDS_IMPROVEMENT
                message = "📚 Acontece novinho(a)!Continue estudando para melhorar!"

            return percentage, level, message