import numpy as np


def give_bmi_classic(height: list[int | float],
                     weight: list[int | float]) -> list[int | float]:
    """ make bmi (wheight / height ** 2)
        out of theses two lists the classic way """

    res = []
    for a, b in zip(height, weight):
        if a <= 0 or b <= 0:
            continue
        res.append(b / (a ** 2))

    return res


def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """ make bmi (wheight / height ** 2)
        out of theses two lists using numpy """

    h = np.array(height)
    w = np.array(weight)

    if len(h) != len(w):
        raise ValueError("Lists must have the same length")

    if np.any(h <= 0) or np.any(w <= 0):
        raise ValueError("Lists have invalid values")

    res = np.array(w / (h ** 2))

    return res


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """ applies limit """

    res = (bmi > float(limit))
    return res
