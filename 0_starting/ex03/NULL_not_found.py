from typing import Any

def NULL_not_found(obj: Any) -> int:
    match obj:
        case None:
            print("Nothing: None <class 'NoneType'>")
        case float() if obj != obj:
            print("Cheese: nan <class 'float'>")
        case bool() if obj is False:
            print("Fake: False <class 'bool'>")
        case int() if type(obj) is int and obj == 0:
            print("Zero: 0 <class 'int'>")
        case str() if obj == "":
            print("Empty: <class 'str'>")
        case _:
            print("Type not Found")
            return 1

    return 0

