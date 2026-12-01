import numpy as np


class calculator:
    """Calculator doc"""

    def __init__(self, vector) -> None:
        self.vector = vector

    @staticmethod
    def _decorator(f):
        def printf(self, object):
            f(self, object)
            print(self.vector)
        return printf

    @_decorator
    def __add__(self, object) -> None:
        self.vector = [x + object for x in self.vector]

    @_decorator
    def __mul__(self, object) -> None:
        self.vector = [x * object for x in self.vector]

    @_decorator
    def __sub__(self, object) -> None:
        self.vector = [x - object for x in self.vector]

    @_decorator
    def __truediv__(self, object) -> None:
        if object == 0:
            print("Div by 0: no changes mades")
            return
        self.vector = [x / object for x in self.vector]

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        print(f"Dot product is: {(res := np.dot(V1, V2))}")
        return res

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        print(f"Dot product is: {(res := np.add(V1, V2))}")
        return res

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        print(f"Dot product is: {(res := np.subtract(V1, V2))}")
        return res
