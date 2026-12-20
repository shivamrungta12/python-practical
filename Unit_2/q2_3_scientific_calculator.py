# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 2
# Question: 2.3

import math


class NegativeSqrtError(Exception):
    """Raised for the square root of a negative number."""


history = []


def square_root(x):
    if x < 0:
        raise NegativeSqrtError("Cannot take the square root of a negative number.")
    return math.sqrt(x)


BINARY = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
    "pow": math.pow,
}
UNARY = {
    "sqrt": square_root,
    "log": math.log10,
    "ln": math.log,
    "sin": lambda d: math.sin(math.radians(d)),
    "cos": lambda d: math.cos(math.radians(d)),
    "tan": lambda d: math.tan(math.radians(d)),
}


def calculate(op):
    if op in BINARY:
        a = float(input("First number: "))
        b = float(input("Second number: "))
        return f"{a} {op} {b}", BINARY[op](a, b)
    if op in UNARY:
        a = float(input("Number (degrees for trig): "))
        return f"{op}({a})", UNARY[op](a)
    raise ValueError(f"Unknown operation '{op}'")


while True:
    print("\nOperations: + - * / pow sqrt log ln sin cos tan | history | exit")
    op = input("Operation: ").strip().lower()
    if op == "exit":
        break
    if op == "history":
        for number, record in enumerate(history, 1):
            print(f"{number}. {record['expression']} = {record['result']}")
        if not history:
            print("No calculations yet.")
        continue

    status = "FAILED"
    try:
        expression, result = calculate(op)
    except NegativeSqrtError as error:
        print("Error:", error)
    except ZeroDivisionError:
        print("Error: division by zero.")
    except OverflowError:
        print("Error: result is too large.")
    except ValueError as error:
        print("Error: invalid value -", error)
    else:
        result = round(result, 10)
        history.append({"expression": expression, "result": result})
        print("Result:", result)
        status = "SUCCESS"
    finally:
        print(f"[AUDIT] operation={op} status={status} valid_records={len(history)}")
