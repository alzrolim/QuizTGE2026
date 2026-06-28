import tkinter as tk

from config import Config

class WindowUtils:
    """Utilitários para configuração de janelas"""

    @staticmethod
    def configure_window(window: tk.Tk, title: str = "Quiz TGE APP 2025") -> Tuple[int, int]:
        """Configura dimensões e posição da janela"""
        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()

        window_width = int(screen_width * Config.WINDOW_WIDTH_RATIO)
        window_height = int(screen_height * Config.WINDOW_HEIGHT_RATIO)

        pos_x = screen_width - window_width
        pos_y = int((screen_height - window_height) / 2)

        window.title(title)
        window.geometry(f"{window_width}x{window_height}+{pos_x}+{pos_y}")
        window.configure(bg=Config.BACKGROUND_COLOR)

        return window_width, window_height