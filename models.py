from dataclasses import dataclass


@dataclass
class Question:
    id: int
    numero: int
    enunciado: str
    alternativa_a: str
    alternativa_b: str
    alternativa_c: str
    alternativa_d: str
    fonte: str
    gabarito: str

    codigo: str = ""
    dificuldade: str = ""
    tipo_banco: str = ""

    def get_alternatives(self):
        return {
            "a": self.alternativa_a,
            "b": self.alternativa_b,
            "c": self.alternativa_c,
            "d": self.alternativa_d,
        }