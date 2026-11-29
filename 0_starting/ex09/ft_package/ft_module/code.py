from typing import Any


def count_in_list(l: list, s: Any):
    count = 0
    for items in l:
        if items == s:
            count += 1
    return count
