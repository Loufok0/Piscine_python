import numpy
from give_bmi import apply_limit, give_bmi

height = [2.71, 1.15, 1]
weight = [165.3, 38.4, 23]
bmi = give_bmi(height, weight)
print(bmi, type(bmi))
print(apply_limit(bmi, 26))
print(apply_limit(numpy.array([]), 26))
