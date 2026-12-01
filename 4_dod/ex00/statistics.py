from typing import Any
import numpy as np


def good_input(a, ka) -> bool:
    """
        This function check wether
        there is only alphanumeric characters or not
    """

    for n in a:
        if not isinstance(n, (int, float)) or isinstance(n, bool):
            print(n, flush=True)
            print("ERROR")
            return False
    # print(f"args accepted: {a}")

    for k in ka:
        if not isinstance(k, str):
            print(k, flush=True)
            print("ERROR")
            return False
    # print(f"kwargs accepted: {ka}")

    return True


def median(lst):
    """calculate median"""
    n = len(lst)
    s = sorted(lst)
    return (s[n//2-1]/2.0+s[n//2]/2.0, s[n//2])[n % 2] if n else None


def make_things_happend(args, what):
    """make Median, Mean, Quartile, Standard Deviation, or Variance"""

    # print(f"Got args: {args}")
    # print(f"Got what: {what}")

    if what in ("var", "median", "std", "quartile", "mean") and not args:
        print("ERROR")
        return

    match what:
        case "var":
            print(f"var: {np.var(args)} ")

        case "median":
            print(f"median: {median(args)} ")

        case "std":
            print(f"std: {np.std(args)} ")

        case "quartile":
            print(f"quartile: [{np.percentile(args, 25)}, {np.percentile(args, 75)}] ")

        case "mean":
            print(f"mean: {np.sum(args) / len(args)} ")

        case _:
            pass



def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Make some stats"""

    if not kwargs:
        return

    assert good_input(args, kwargs), "Bad arguments"

    for what in kwargs.values():
        make_things_happend(args, what)

    return 42
