# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 2
# Question: 2.2

operation_count = 0  # global counter


def track():
    global operation_count
    operation_count += 1


def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    return 1 if n < 2 else n * factorial(n - 1)


def recursive_sum(data):
    return 0 if not data else data[0] + recursive_sum(data[1:])


def binary_search(data, target, low=0, high=None):
    if high is None:
        high = len(data) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if data[mid] == target:
        return mid
    if data[mid] < target:
        return binary_search(data, target, mid + 1, high)
    return binary_search(data, target, low, mid - 1)


def greet(name, message="Welcome"):
    """Default and keyword arguments."""
    return f"{message}, {name}!"


def scope_demo():
    operation_count = 100  # local variable, global one is unchanged
    return operation_count


def pipeline(numbers, discount=10):
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * (1 - discount / 100), 2), cleaned))
    squared = list(map(lambda x: x ** 2, evens))
    return cleaned, evens, discounted, squared


def read_list():
    return [int(x) for x in input("Numbers separated by spaces: ").split()]


while True:
    print("\n1.Fibonacci  2.Factorial  3.List sum  4.Binary search")
    print("5.Arguments & scope  6.Data pipeline  7.Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "1":
            n = int(input("How many terms (1-30): "))
            if not 1 <= n <= 30:
                raise ValueError("terms must be 1-30")
            print([fibonacci(i) for i in range(n)])
        elif choice == "2":
            n = int(input("Number (0-500): "))
            if not 0 <= n <= 500:
                raise ValueError("number must be 0-500")
            print("Factorial:", factorial(n))
        elif choice == "3":
            print("Sum:", recursive_sum(read_list()))
        elif choice == "4":
            data = sorted(read_list())
            target = int(input("Search for: "))
            index = binary_search(data, target)
            print("Sorted list:", data)
            print(f"Found at index {index}" if index >= 0 else "Not found")
        elif choice == "5":
            print(greet("Student"))
            print(greet(message="Good morning", name="Student"))
            print("Local value:", scope_demo())
            print("Global operations so far:", operation_count)
        elif choice == "6":
            cleaned, evens, discounted, squared = pipeline(read_list())
            print("Non-negative :", cleaned)
            print("Evens        :", evens)
            print("10% off      :", discounted)
            print("Squared evens:", squared)
        elif choice == "7":
            print("Total operations executed:", operation_count)
            break
        else:
            print("Invalid choice.")
            continue
        track()
    except (ValueError, RecursionError) as error:
        print("Error:", error)
