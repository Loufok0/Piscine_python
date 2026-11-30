import sys

sys.path.append("../ex02/")
from load_image import ft_load  # noqa: E402        -> to avoid duplicates

print(ft_load("animal.jpeg"))
