import sys

sys.path.append("../ex01/")
from S1E7 import Baratheon, Lannister   # noqa E402  -> to avoid duplicates


class King(Baratheon, Lannister):

    def set_hairs(self, hairs):
        self.hairs = hairs

    def set_eyes(self, eyes):
        self.eyes = eyes

    def get_hairs(self):
        return self.hairs

    def get_eyes(self):
        return self.eyes
    # your code here
