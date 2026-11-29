import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """ Return a list based on the familly list passed
        The list is sliced based on the start and end arguments
    """

    try:
        f = np.array(family)
        # print(f)
        print(f"My shape is : {f.shape}")

        f = f[start:end]

        # print(f)
        print(f"My new shape is : {f.shape}")

        return f

    except ValueError as e:
        print(f"Error: {e}")
