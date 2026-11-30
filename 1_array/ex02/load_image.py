import numpy as np
from PIL import Image as Im


def ft_load(path: str) -> list:

    try:
        with Im.open(path) as im:
            data = np.array(im.get_flattened_data())

            x, y = im.size
            print(f"The shape of image is: ({x}, {y}, {data.shape[1]})")

            return im.get_flattened_data()

    except FileNotFoundError as e:
        print(f"Error: {e}")
    except PermissionError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Other error: {e}")
