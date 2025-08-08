def do_pow(base: float, exp: float) -> float:
    return base ** exp

def do_fact(n: int) -> int:
    if n < 0:
        raise ValueError("Negative factorial not allowed")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def do_fib(n: int) -> int:
    if n < 0:
        raise ValueError("Negative fibonacci not allowed")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
