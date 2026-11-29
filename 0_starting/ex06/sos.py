import sys


def good_input(s: str) -> bool:
    """
        This function check wether
        there is only alphanumeric characters or not
    """
    for letter in s:
        if not letter.isalnum() and letter != ' ':
            return False
    return True


def convert(s: str) -> str:
    """ Convert Letters from the srting s into morse code """

    equ = {
                ' ': '/', 'A': '.-', 'B': '-...',
                'C': '-.-.', 'D': '-..', 'E': '.',
                'F': '..-.', 'G': '--.', 'H': '....',
                'I': '..', 'J': '.---', 'K': '-.-',
                'L': '.-..', 'M': '--', 'N': '-.',
                'O': '---', 'P': '.--.', 'Q': '--.-',
                'R': '.-.', 'S': '...', 'T': '-',
                'U': '..-', 'V': '...-', 'W': '.--',
                'X': '-..-', 'Y': '-.--', 'Z': '--..',
                '1': '.----', '2': '..---', '3': '...--',
                '4': '....-', '5': '.....', '6': '-....',
                '7': '--...', '8': '---..', '9': '----.',
                '0': '-----',
            }

    res = ""
    for letter in s:
        res += equ[letter.upper()]
        res += ' '
        # print(res)

    return res


def main():
    """this is the main function, the beginning of everything!"""

    try:
        assert (len(sys.argv) == 2 and good_input(sys.argv[1])), \
            "the arguments are bad"
        print(convert(sys.argv[1]))
        return 0

    except AssertionError as e:
        print(f"AssertionError: {e}")
    except Exception as e:
        print(f"Any other error: {e}")
    except KeyboardInterrupt as e:
        print(f"What did you expect ? x)\nHere is your error: {e}")

    return 42


if __name__ == "__main__":
    main()
