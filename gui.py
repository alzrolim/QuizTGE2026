import tkinter as tk
from tkinter import ttk, messagebox

from config import Config
from quiz import QuizApplication
from utils import WindowUtils


class InitialScreen:
    """Tela inicial para configuração do quiz"""

    def __init__(self, master: tk.Tk):
        self.master = master
        self.width, self.height = WindowUtils.configure_window(self.master)
        self.quantity_var = tk.IntVar(value=40)

        self._create_interface()

    def _create_interface(self):
        """Cria a interface da tela inicial"""

        main_frame = tk.Frame(self.master, bg=Config.BACKGROUND_COLOR)
        main_frame.pack(expand=True, fill="both")

        center_frame = tk.Frame(main_frame, bg=Config.BACKGROUND_COLOR)
        center_frame.pack(expand=True)

        title_label = tk.Label(
            center_frame,
            text="Quiz TGE APP 2025",
            font=("Arial", 18, "bold"),
            bg=Config.BACKGROUND_COLOR,
            fg=Config.TEXT_COLOR
        )
        title_label.pack(pady=30)

        instruction_label = tk.Label(
            center_frame,
            text="Escolha a quantidade de questões:",
            font=("Arial", 14),
            bg=Config.BACKGROUND_COLOR,
            fg=Config.SECONDARY_TEXT_COLOR
        )
        instruction_label.pack(pady=15)

        options = [10, 20, 30, 40, 50]

        self.dropdown = ttk.Combobox(
            center_frame,
            textvariable=self.quantity_var,
            values=options,
            font=("Arial", 12),
            state="readonly",
            width=15
        )
        self.dropdown.pack(pady=15)

        start_button = tk.Button(
            center_frame,
            text="Iniciar Quiz",
            font=("Arial", 14, "bold"),
            bg=Config.BUTTON_COLOR,
            fg=Config.TEXT_COLOR,
            width=20,
            height=2,
            command=self._start_quiz
        )
        start_button.pack(pady=30)

    def _start_quiz(self):
        """Inicia o quiz com a quantidade selecionada"""

        total = self.quantity_var.get()

        if total <= 0:
            messagebox.showerror("Erro", "Escolha uma quantidade válida.")
            return

        self.master.destroy()
        QuizApplication(total)