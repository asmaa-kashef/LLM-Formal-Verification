from nagini_contracts.contracts import *

def add(a: int, b: int) -> int:
    Requires(a >= 0)
    Requires(b >= 0)
    Ensures(Result() == a + b)
    return a + b
