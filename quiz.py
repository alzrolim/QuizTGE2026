import tkinter as tk
from tkinter import ttk
from typing import Optional

from config import Config
from question_manager import QuestionManager
from performance import PerformanceEvaluator
from utils import WindowUtils


class QuizApplication:
    """Aplicação principal do quiz."""

    def __init__(self, total_questions: int):
        self.total_questions = total_questions
        self.current_index = 0
        self.correct_answers = 0
        self.is_quiz_active = True

        self.question_manager = QuestionManager()
        self.performance_evaluator = PerformanceEvaluator()

        self.questions = self.question_manager.prepare_questions(total_questions)
        self.current_correct_answer: Optional[str] = None

        self.root = tk.Tk()
        self.width, self.height = WindowUtils.configure_window(
            self.root,
            "Quiz TGE APP 2025"
        )
        self.root.protocol("WM_DELETE_WINDOW", self._close_quiz)

        self._create_interface()
        self._show_question()
        self.root.mainloop()

    def _create_interface(self):
        """Cria a interface do quiz."""

        main_frame = tk.Frame(self.root, bg=Config.BACKGROUND_COLOR)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        self.progress_bar = ttk.Progressbar(
            main_frame,
            length=self.width - 100,
            mode="determinate",
            maximum=len(self.questions)
        )
        self.progress_bar.pack(pady=20)

        self.question_label = tk.Label(
            main_frame,
            text="",
            wraplength=self.width - 100,
            justify="left",
            font=("Arial", 13),
            bg=Config.BACKGROUND_COLOR,
            fg=Config.TEXT_COLOR
        )
        self.question_label.pack(pady=30)

        buttons_frame = tk.Frame(main_frame, bg=Config.BACKGROUND_COLOR)
        buttons_frame.pack(fill="x", pady=20)

        self.alternative_buttons = {}

        for letter in ["a", "b", "c", "d"]:
            button = tk.Button(
                buttons_frame,
                text="",
                font=("Arial", 12),
                bg=Config.BUTTON_COLOR,
                fg=Config.TEXT_COLOR,
                wraplength=self.width - 150,
                justify="left",
                anchor="w",
                padx=15,
                pady=8,
                command=lambda selected=letter: self._answer_question(selected)
            )
            button.pack(pady=8, padx=30, fill="x")
            self.alternative_buttons[letter] = button

    def _show_question(self):
        """Mostra a questão atual."""

        if not self.is_quiz_active:
            return

        if self.current_index >= len(self.questions):
            self._finish_quiz()
            return

        question = self.questions[self.current_index]
        self.current_correct_answer = question.gabarito

        question_text = (
            f"Pergunta {self.current_index + 1} de {len(self.questions)}\n"
            f"Tipo: {question.tipo_banco}\n"
            f"Código: {question.codigo if question.codigo else 'Não informado'}\n"
            f"Dificuldade: {question.dificuldade if question.dificuldade else 'Não informado'}\n\n"
            f"{question.enunciado}\n\n"
            f"Fonte: {question.fonte}"
        )

        self.question_label.config(text=question_text)

        alternatives = question.get_alternatives()

        for letter, button in self.alternative_buttons.items():
            button.config(text=f"{letter.upper()}) {alternatives[letter]}")

        self.progress_bar["value"] = self.current_index

    def _answer_question(self, answer: str):
        """Processa a resposta do usuário."""

        if not self.is_quiz_active:
            return

        question = self.questions[self.current_index]
        is_correct = answer == self.current_correct_answer

        if is_correct:
            self.correct_answers += 1

        self._show_answer_popup(
            is_correct=is_correct,
            selected_answer=answer,
            correct_answer=self.current_correct_answer,
            question=question
        )

    def _show_answer_popup(
        self,
        is_correct: bool,
        selected_answer: str,
        correct_answer: str,
        question
    ):
        """Mostra uma janela personalizada após cada resposta."""

        popup = tk.Toplevel(self.root)
        popup.title("Resultado da Resposta")
        popup.configure(bg=Config.BACKGROUND_COLOR)
        popup.resizable(False, False)

        popup_width = 520
        popup_height = 280

        pos_x = self.root.winfo_x() + (self.root.winfo_width() - popup_width) // 2
        pos_y = self.root.winfo_y() + (self.root.winfo_height() - popup_height) // 2

        popup.geometry(f"{popup_width}x{popup_height}+{pos_x}+{pos_y}")

        popup.transient(self.root)
        popup.grab_set()

        if is_correct:
            title = "✅ Resposta correta"
            message = "Muito bem! Você acertou esta questão."
            title_color = Config.SUCCESS_COLOR
        else:
            title = "❌ Resposta incorreta"
            message = "A alternativa correta era:"
            title_color = Config.ERROR_COLOR

        title_label = tk.Label(
            popup,
            text=title,
            font=("Arial", 16, "bold"),
            bg=Config.BACKGROUND_COLOR,
            fg=title_color
        )
        title_label.pack(pady=(25, 10))

        message_label = tk.Label(
            popup,
            text=message,
            font=("Arial", 12),
            bg=Config.BACKGROUND_COLOR,
            fg=Config.TEXT_COLOR
        )
        message_label.pack(pady=5)

        if not is_correct:
            alternatives = question.get_alternatives()
            correct_text = alternatives[correct_answer]

            correct_label = tk.Label(
                popup,
                text=f"{correct_answer.upper()}) {correct_text}",
                font=("Arial", 12, "bold"),
                bg=Config.BUTTON_COLOR,
                fg=Config.TEXT_COLOR,
                wraplength=460,
                justify="left",
                padx=15,
                pady=12
            )
            correct_label.pack(pady=15, padx=25, fill="x")

        continue_button = tk.Button(
            popup,
            text="Continuar",
            font=("Arial", 12, "bold"),
            bg=Config.BUTTON_COLOR,
            fg=Config.TEXT_COLOR,
            width=15,
            command=lambda: self._close_answer_popup(popup)
        )
        continue_button.pack(pady=15)

        popup.bind("<Return>", lambda event: self._close_answer_popup(popup))
        popup.focus_force()

    def _close_answer_popup(self, popup: tk.Toplevel):
        """Fecha o popup e avança para a próxima questão."""

        popup.destroy()
        self._next_question()

    def _next_question(self):
        """Avança para a próxima questão."""

        if not self.is_quiz_active:
            return

        self.current_index += 1
        self._show_question()

    def _finish_quiz(self):
        """Finaliza o quiz e mostra resultados."""

        if not self.is_quiz_active:
            return

        self.is_quiz_active = False

        percentage, level, message = self.performance_evaluator.evaluate_performance(
            self.correct_answers,
            len(self.questions)
        )

        result_text = (
            "Quiz Finalizado!\n\n"
            f"Você acertou {self.correct_answers} de {len(self.questions)} questões.\n"
            f"Percentual de acerto: {percentage:.1f}%\n\n"
            f"{message}"
        )

        self._show_final_result(result_text)

    def _show_final_result(self, result_text: str):
        """Mostra o resultado final em uma janela modal."""

        result_window = tk.Toplevel(self.root)
        result_window.title("Resultado Final")
        result_window.configure(bg=Config.BACKGROUND_COLOR)

        result_width = 400
        result_height = 300

        pos_x = (self.root.winfo_screenwidth() - result_width) // 2
        pos_y = (self.root.winfo_screenheight() - result_height) // 2

        result_window.geometry(
            f"{result_width}x{result_height}+{pos_x}+{pos_y}"
        )

        result_window.transient(self.root)
        result_window.grab_set()

        result_label = tk.Label(
            result_window,
            text=result_text,
            font=("Arial", 12),
            bg=Config.BACKGROUND_COLOR,
            fg=Config.TEXT_COLOR,
            justify="center"
        )
        result_label.pack(pady=30)

        buttons_frame = tk.Frame(result_window, bg=Config.BACKGROUND_COLOR)
        buttons_frame.pack(pady=20)

        retry_button = tk.Button(
            buttons_frame,
            text="Tentar Novamente",
            font=("Arial", 12, "bold"),
            bg=Config.SUCCESS_COLOR,
            fg=Config.TEXT_COLOR,
            width=15,
            height=2,
            command=lambda: self._retry_quiz(result_window)
        )
        retry_button.pack(side="left", padx=10)

        exit_button = tk.Button(
            buttons_frame,
            text="Sair",
            font=("Arial", 12, "bold"),
            bg=Config.ERROR_COLOR,
            fg=Config.TEXT_COLOR,
            width=15,
            height=2,
            command=lambda: self._exit_application(result_window)
        )
        exit_button.pack(side="right", padx=10)

    def _retry_quiz(self, result_window: tk.Toplevel):
        """Reinicia o quiz."""

        result_window.destroy()
        self._close_quiz()

        from gui import InitialScreen

        root = tk.Tk()
        InitialScreen(root)
        root.mainloop()

    def _exit_application(self, result_window: tk.Toplevel):
        """Sai da aplicação."""

        result_window.destroy()
        self._close_quiz()

    def _close_quiz(self):
        """Fecha o quiz."""

        self.is_quiz_active = False

        if self.root:
            self.root.destroy()