import numpy as np
from PIL import Image as Im


def ft_load(path: str) -> list:

    try:
        with Im.open(path) as im:
            data = np.asarray(im)

            print(f"The shape of image is: {data.shape}")

            return data

    except FileNotFoundError as e:
        print(f"Error: {e}")
    except PermissionError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Other error: {e}")


# ft_load("./animal.jpeg")
