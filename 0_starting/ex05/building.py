import sys


def for_string(s: str):
    """A loop that check and count characters in the string to make st stats"""

    icCsp = [0, 0, 0, 0, 0]  # stands for int, char, Char, space, ponct
    for letter in s:

        if letter.isprintable() and not (letter.isspace() or letter.isalnum()):
            # print("ponctuation marks")
            icCsp[4] += 1

        elif letter.isdigit():
            # print("int")
            icCsp[0] += 1

        elif letter.islower():
            # print("lower")
            icCsp[1] += 1

        elif letter.isupper():
            # print("upper")
            icCsp[2] += 1

        elif letter.isspace():
            # print("space")
            icCsp[3] += 1
            print(letter)

    return icCsp


def main():
    """this is the main function, the beginning of everything!"""

    try:
        assert len(sys.argv) <= 2, "Need only 1 argument"
        if len(sys.argv) == 1:
            print("What is the text to count?", flush=True)
            icCsp = for_string(sys.stdin.read())
        else:
            icCsp = for_string(sys.argv[1])
        print(f"The text contains {sum(icCsp)} characters")
        print(f"{icCsp[2]} upper letters")
        print(f"{icCsp[1]} lower letters")
        print(f"{icCsp[4]} punctuation marks")
        print(f"{icCsp[3]} spaces")
        print(f"{icCsp[0]} digits")

    except AssertionError as e:
        print(f"AssertionError: {e}")
    except Exception as e:
        print(f"Any other error: {e}")
    except KeyboardInterrupt as e:
        print(f"What did you expect ? x)\nHere is your error: {e}")

    return 42


if __name__ == "__main__":
    main()
