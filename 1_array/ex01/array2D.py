import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    f = np.array(family)
    # print(f)
    print(f"My shape is : {f.shape}")

    f = f[start:end]

    # print(f)
    print(f"My new shape is : {f.shape}")
    return f
