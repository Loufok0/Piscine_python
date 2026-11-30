import sys

import numpy
from matplotlib import pyplot as plt

sys.path.append("../ex02/")
from load_image import ft_load  # noqa: E402        -> to avoid duplicates


def main():
    """ Main func """

    try:
        if len(sys.argv) == 2:
            im = ft_load(sys.argv[1])
        else:
            im = ft_load("animal.jpeg")
        print(im)

        sliced = im[0:400, 0:400, 0:1]

        print(f"The shape after slicing : {sliced.shape} or {
              (sliced2 := numpy.squeeze(sliced)).shape}")
        print(sliced)

        # HEEEEEEEERE
        rotated = numpy.array(list(zip(*sliced2)))
        print(f"New shape after transpose : {(rotated).shape}")
        print(rotated)

        plt.imshow(rotated, cmap="gray")
        plt.xlabel("X-Axis")
        plt.ylabel("Y-Axis")
        plt.show()

    except AssertionError as e:
        print(f"AssertionError: {e}")
    except Exception as e:
        print(f"Any other error: {e}")
    except KeyboardInterrupt as e:
        print(f"What did you expect ? x)\nHere is your Key Interr error: {e}")


if __name__ == "__main__":
    main()

    
