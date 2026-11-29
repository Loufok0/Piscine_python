from typing import Any


def ft_filter(function, iterable):
    """Return an iterator yielding those items of iterable for which
function(item) is true.  If function is None, return the items that
are true.
    """
    for obj in iterable:
        if function(obj):
            yield obj


def test(i: Any):
    try:
        return i > 5
    except TypeError:
        return i == 'a'


def main():
    print("ft_filter:")
    print(ft_filter.__doc__)
    print("original filter:")
    print(filter.__doc__)

    arrs = [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
            ["a", "b"],
            [],
            ]

    for arr in arrs:
        print(f"Testing with {arr}")
        print("ft_filter:")
        selected = ft_filter(test, arr)
        while ret := next(selected, False):
            print(ret)

        print("original filter:")
        selected = filter(test, arr)
        while ret := next(selected, False):
            print(ret)




    return 42


if __name__ == "__main__":
    main()
