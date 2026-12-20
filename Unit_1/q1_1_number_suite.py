# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 1
# Question: 1.1

def read_int(prompt, minimum=1):
    """Keep asking until a valid integer >= minimum is entered."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Invalid input. Enter a whole number.")
            continue
        if value < minimum:
            print(f"Enter a number >= {minimum}.")
            continue
        return value


def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime factors & prime check")
    print("2. Armstrong & palindrome check")
    print("3. GCD / LCM")
    print("4. Numeric pyramid")
    print("5. Future option")
    print("6. Exit")
    choice = input("Enter choice: ").strip()

    if choice == "1":
        n = read_int("Enter a number (>=2): ", 2)
        factors = prime_factors(n)
        print("Prime factors:", factors)
        print(n, "is prime" if len(factors) == 1 else "is not prime")
    elif choice == "2":
        n = read_int("Enter a number: ", 0)
        digits = str(n)
        total = 0
        for ch in digits:
            total += int(ch) ** len(digits)
        print("Armstrong:", "Yes" if total == n else "No")
        print("Palindrome:", "Yes" if digits == digits[::-1] else "No")
    elif choice == "3":
        a = read_int("First number: ")
        b = read_int("Second number: ")
        x, y = a, b
        while y:
            x, y = y, x % y
        print("GCD:", x)
        print("LCM:", a * b // x)
    elif choice == "4":
        rows = read_int("Number of rows: ")
        for i in range(1, rows + 1):
            print(" " * (rows - i) * 2, end="")
            for j in range(1, i + 1):
                print(j, end=" ")
            for j in range(i - 1, 0, -1):
                print(j, end=" ")
            print()
    elif choice == "5":
        pass  # placeholder for a future feature
        print("Coming soon.")
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
        continue
