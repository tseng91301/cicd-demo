def add(a: int, b: int) -> int:
    return a + b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("除數不能為零")
    return a / b


def minus(a: int, b: int) -> int:
    return a - b


if __name__ == "__main__":
    print(f"2 + 3 = {add(2, 3)}")
