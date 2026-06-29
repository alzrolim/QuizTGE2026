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
        self.selected_answer: Optional[str] = None

        self.root = tk.Tk()
        self.width, self.height = WindowUtils.configure_window(
            self.root,
            "Quiz TGE APP 2025"
        )

        self.root.protocol("WM_DELETE_WINDOW", self._close_quiz)

        self.main_frame = tk.Frame(self.root, bg=Config.BACKGROUND_COLOR)
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        self._create_quiz_interface()
        self._show_question()
        self.root.mainloop()

    # --------------------- Criação e limpeza de telas ---------------------
    def _clear_main_frame(self):
        """Remove todos os widgets da tela principal."""

        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def _create_quiz_interface(self):
        """Cria a interface principal do quiz."""

        self._clear_main_frame()

        self.progress_bar = ttk.Progressbar(
            self.main_frame,
            length=self.width - 100,
            mode="determinate",
            maximum=len(self.questions)
        )
        self.progress_bar.pack(pady=(10, 20))

        self.question_label = tk.Label(
            self.main_frame,
            text="",
            wraplength=self.width - 100,
            justify="left",
            font=("Arial", 13),
            bg=Config.BACKGROUND_COLOR,
            fg=Config.TEXT_COLOR
        )
        self.question_label.pack(pady=(10, 25), fill="x")

        buttons_frame = tk.Frame(self.main_frame, bg=Config.BACKGROUND_COLOR)
        buttons_frame.pack(fill="x", pady=10)

        self.alternative_buttons = {}

        for letter in ["a", "b", "c", "d"]:
            button = tk.Button(
                buttons_frame,
                text="",
                font=("Arial", 12),
                bg=Config.BUTTON_COLOR,
                fg=Config.TEXT_COLOR,
                activebackground=Config.SECONDARY_TEXT_COLOR,
                activeforeground=Config.BACKGROUND_COLOR,
                wraplength=self.width - 150,
                justify="left",
                anchor="w",
                padx=15,
                pady=9,
                command=lambda selected=letter: self._answer_question(selected)
            )
            button.pack(pady=8, padx=30, fill="x")
            self.alternative_buttons[letter] = button

    # --------------------- Tela da pergunta ---------------------
    def _show_question(self):
        """Mostra a questão atual."""

        if not self.is_quiz_active:
            return

        if self.current_index >= len(self.questions):
            self._finish_quiz()
            return

        self._create_quiz_interface()

        question = self.questions[self.current_index]
        self.current_correct_answer = question.gabarito
        self.selected_answer = None

        question_text = (
            f"Pergunta {self.current_index + 1} de {len(self.questions)}\n"
            f"Tipo: {question.tipo_banco if question.tipo_banco else 'Não informado'}\n"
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
        """Processa a resposta do usuário e abre a tela de correção."""

        if not self.is_quiz_active:
            return

        question = self.questions[self.current_index]
        self.selected_answer = answer
        is_correct = answer == self.current_correct_answer

        if is_correct:
            self.correct_answers += 1

        self._show_correction_screen(
            question=question,
            selected_answer=answer,
            correct_answer=self.current_correct_answer,
            is_correct=is_correct
        )

    # --------------------- Tela de correção inline ---------------------
    def _show_correction_screen(
        self,
        question,
        selected_answer: str,
        correct_answer: str,
        is_correct: bool
    ):
        """Mostra a correção na própria janela principal."""

        self._clear_main_frame()

        top_color = Config.SUCCESS_COLOR if is_correct else Config.ERROR_COLOR
        header_text = "✅ RESPOSTA CORRETA" if is_correct else "❌ RESPOSTA INCORRETA"

        top_bar = tk.Frame(self.main_frame, bg=top_color, height=8)
        top_bar.pack(fill="x", pady=(0, 18))

        header_label = tk.Label(
            self.main_frame,
            text=header_text,
            font=("Arial", 17, "bold"),
            bg=Config.BACKGROUND_COLOR,
            fg=top_color
        )
        header_label.pack(pady=(5, 5))

        question_info = tk.Label(
            self.main_frame,
            text=f"Questão {self.current_index + 1} de {len(self.questions)}",
            font=("Arial", 11),
            bg=Config.BACKGROUND_COLOR,
            fg=Config.SECONDARY_TEXT_COLOR
        )
        question_info.pack(pady=(0, 18))

        alternatives = question.get_alternatives()
        selected_text = alternatives[selected_answer]
        correct_text = alternatives[correct_answer]

        self._create_answer_card(
            title="Sua resposta",
            answer=f"{selected_answer.upper()}) {selected_text}",
            title_color=Config.SECONDARY_TEXT_COLOR,
            background=Config.BUTTON_COLOR,
            bold=False
        )

        if not is_correct:
            if not is_correct:
                question_frame = tk.Frame(
                    self.main_frame,
                    bg=Config.BUTTON_COLOR,
                    padx=16,
                    pady=12
                )
                question_frame.pack(fill="x", padx=35, pady=(10, 12))

                question_title = tk.Label(
                    question_frame,
                    text="Pergunta:",
                    font=("Arial", 10, "bold"),
                    bg=Config.BUTTON_COLOR,
                    fg=Config.SECONDARY_TEXT_COLOR,
                    anchor="w"
                )
                question_title.pack(fill="x")

                question_label = tk.Label(
                    question_frame,
                    text=question.enunciado,
                    font=("Arial", 11),
                    bg=Config.BUTTON_COLOR,
                    fg=Config.TEXT_COLOR,
                    wraplength=self.width - 150,
                    justify="left",
                    anchor="w"
                )
                question_label.pack(fill="x", pady=(6, 0))
            self._create_answer_card(
                title="Resposta correta",
                answer=f"{correct_answer.upper()}) {correct_text}",
                title_color=Config.SUCCESS_COLOR,
                background="#263326",
                bold=True
            )

        self._create_metadata_card(question)

        continue_button = tk.Button(
            self.main_frame,
            text="Continuar",
            font=("Arial", 12, "bold"),
            bg=Config.BUTTON_COLOR,
            fg=Config.TEXT_COLOR,
            activebackground=Config.SECONDARY_TEXT_COLOR,
            activeforeground=Config.BACKGROUND_COLOR,
            width=18,
            height=2,
            command=self._next_question
        )
        continue_button.pack(pady=(14, 8))

        hint_label = tk.Label(
            self.main_frame,
            text="Pressione Enter ou Espaço para continuar",
            font=("Arial", 9),
            bg=Config.BACKGROUND_COLOR,
            fg=Config.SECONDARY_TEXT_COLOR
        )
        hint_label.pack()

        self.root.bind("<Return>", self._continue_from_keyboard)
        self.root.bind("<space>", self._continue_from_keyboard)
        continue_button.focus_set()

    def _create_answer_card(
        self,
        title: str,
        answer: str,
        title_color: str,
        background: str,
        bold: bool = False
    ):
        """Cria um bloco visual para resposta selecionada ou correta."""

        card = tk.Frame(
            self.main_frame,
            bg=background,
            padx=16,
            pady=12
        )
        card.pack(fill="x", padx=45, pady=(6, 10))

        title_label = tk.Label(
            card,
            text=title.upper(),
            font=("Arial", 10, "bold"),
            bg=background,
            fg=title_color,
            anchor="w"
        )
        title_label.pack(fill="x")

        answer_label = tk.Label(
            card,
            text=answer,
            font=("Arial", 12, "bold" if bold else "normal"),
            bg=background,
            fg=Config.TEXT_COLOR,
            wraplength=self.width - 170,
            justify="left",
            anchor="w"
        )
        answer_label.pack(fill="x", pady=(7, 0))

    def _create_metadata_card(self, question):
        """Mostra metadados da questão."""

        metadata_frame = tk.Frame(
            self.main_frame,
            bg=Config.BACKGROUND_COLOR,
            padx=10,
            pady=6
        )
        metadata_frame.pack(fill="x", padx=45, pady=(6, 8))

        metadata_text = (
            f"Código: {question.codigo if question.codigo else 'Não informado'}   |   "
            f"Origem: {question.tipo_banco if question.tipo_banco else 'Não informado'}   |   "
            f"Dificuldade: {question.dificuldade if question.dificuldade else 'Não informado'}"
        )

        metadata_label = tk.Label(
            metadata_frame,
            text=metadata_text,
            font=("Arial", 10),
            bg=Config.BACKGROUND_COLOR,
            fg=Config.SECONDARY_TEXT_COLOR,
            wraplength=self.width - 120,
            justify="center"
        )
        metadata_label.pack(fill="x")

    def _continue_from_keyboard(self, event=None):
        """Permite avançar usando Enter ou Espaço."""

        self.root.unbind("<Return>")
        self.root.unbind("<space>")
        self._next_question()

    # --------------------- Navegação e finalização ---------------------
    def _next_question(self):
        """Avança para a próxima questão."""

        if not self.is_quiz_active:
            return

        self.root.unbind("<Return>")
        self.root.unbind("<space>")

        self.current_index += 1
        self._show_question()

    def _finish_quiz(self):
        """Finaliza o quiz e mostra o resultado."""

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
        """Mostra o resultado final."""

        result_window = tk.Toplevel(self.root)
        result_window.title("Resultado Final")
        result_window.configure(bg=Config.BACKGROUND_COLOR)

        result_width = 420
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
        """Encerra a aplicação."""

        result_window.destroy()
        self._close_quiz()

    def _close_quiz(self):
        """Fecha a janela do quiz."""

        self.is_quiz_active = False

        if self.root:
            self.root.destroy()
