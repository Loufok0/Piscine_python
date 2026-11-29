import sys


def good_args(av: list) -> bool:
    """ check wether the args are like intended """

    return not \
        (len(av) != 3 or not isinstance(av[1], str)
         or not av[2].lstrip("-+").isdigit())


def sort(string: str, size: int) -> list:
    res = []
    buff = ""
    count = 0

    for letter in string:

        if letter.isspace():
            if count > size:
                res.append(buff)
            count = 0
            buff = ""
            continue

        count += 1
        buff += letter

    if count > size:
        res.append(buff)

    return res


def main():
    """main func"""

    try:
        assert good_args(sys.argv), "the arguments are bad"

        print(sort(sys.argv[1], int(sys.argv[2])))

    except AssertionError as e:
        print(f"AssertionError: {e}")
    except Exception as e:
        print(f"Any other error: {e}")
    except KeyboardInterrupt as e:
        print(f"What did you expect ? x)\nHere is your error: {e}")

    return 0


if __name__ == "__main__":
    main()
