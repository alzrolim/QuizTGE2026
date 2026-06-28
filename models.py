from dataclasses import dataclass

@dataclass
class Question:
    """Representa uma questão do quiz"""
    id: int
    numero: int
    enunciado: str
    alternativa_a: str
    alternativa_b: str
    alternativa_c: str
    alternativa_d: str
    fonte: str
    gabarito: str

    def get_alternatives(self) -> dict:
        """Retorna um dicionário com as alternativas"""
        return {
            'a': self.alternativa_a,
            'b': self.alternativa_b,
            'c': self.alternativa_c,
            'd': self.alternativa_d
        }