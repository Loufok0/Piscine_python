import sys


def main():
    # print(sys.argv)
    try:
        assert len(sys.argv) == 2, "more than one argument is provided"
        assert sys.argv[1].lstrip("-+").isdigit(), "argument is not an integer"

        if int(sys.argv[1]) % 2 != 0 or int(sys.argv[1]) == 0:
            print("I'm Even.")
        else:
            print("I'm Odd.")
    except AssertionError as e:
        print(f"AssertionError: {e}")

    except Exception as e:
        print(f"Any other error: {e}")


if __name__ == "__main__":
    main()

