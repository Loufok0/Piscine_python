from typing import Any


def all_thing_is_obj(object: Any) -> int:
    t = type(object)
    name = (str(t)[8:-2])
    name = name.capitalize()
    if isinstance(object, str):
        print( f"{object} is in the kitchen : {t}" )
    else:
        print( f"{name}: {t}" )
    return (42)
