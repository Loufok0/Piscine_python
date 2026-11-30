import sys

sys.path.append("../ex00/")
from S1E9 import Character  # noqa: E402        -> to avoid duplicates


class Baratheon(Character):
    """Representing the Baratheon family."""

    family_name = "Baratheon"
    eyes = "brown"
    hairs = "dark"

    def __init__(self, first_name, is_alive=True):
        super().__init__(first_name, is_alive)
        self.eyes = "brown"
        self.hairs = "dark"

    def __str__(self):
        ret = f"<bound method Baratheon.__str__ of Vector: \
                ('{self.family_name}', '{self.eyes}', '{self.hairs}')>"
        return ret

    def __repr__(self):
        ret = f"<bound method Baratheon.__repr__ of Vector: \
                ('{self.family_name}', '{self.eyes}', '{self.hairs}')>"
        return ret


class Lannister(Character):
    """Representing the Lannister family."""

    family_name = "Lannister"
    eyes = "blue"
    hairs = "light"

    def __init__(self, first_name, is_alive=True):
        super().__init__(first_name, is_alive)
        self.eyes = "blue"
        self.hairs = "light"

    def __str__(self):
        ret = f"<bound method Lannister.__str__ of Vector: \
                ('{self.family_name}', '{self.eyes}', '{self.hairs}')>"
        return ret

    def __repr__(self):
        ret = f"<bound method Lannister.__repr__ of Vector: \
                ('{self.family_name}', '{self.eyes}', '{self.hairs}')>"
        return ret

    @classmethod
    def create_lannister(cls, first_name, is_alive=True):
        return cls(first_name, is_alive)
