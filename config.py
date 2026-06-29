from pathlib import Path


class Config:
    """Configurações globais"""

    WINDOW_WIDTH_RATIO = 0.7
    WINDOW_HEIGHT_RATIO = 0.7

    BACKGROUND_COLOR = "#1e1e1e"
    TEXT_COLOR = "#ffffff"
    SECONDARY_TEXT_COLOR = "#cccccc"

    BUTTON_COLOR = "#333333"

    SUCCESS_COLOR = "#4CAF50"
    ERROR_COLOR = "#f44336"

    SPECIFIC_QUESTIONS_RATIO = 0.6

    EXCELLENT_THRESHOLD = 70
    GOOD_THRESHOLD = 50


class DatabasePath:
    """Localização dos bancos"""

    BASE_DIR = Path(__file__).parent

    SPECIFIC_QUESTIONS = BASE_DIR / "databases" / "questoesEspecificas.db"
    GENERAL_QUESTIONS = BASE_DIR / "databases" / "questoesGerais.db"