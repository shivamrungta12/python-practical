# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 1
# Question: 1.3

PASS_MARK = 40


def read_number(prompt, cast, low, high):
    while True:
        try:
            value = cast(input(prompt))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"Enter a value between {low} and {high}.")


def grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 65:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= PASS_MARK:
        return "D"
    return "F"


n = read_number("Number of students: ", int, 1, 500)
students = ()
for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = read_number("  Roll no: ", int, 1, 10**12)
    name = input("  Name: ").strip() or f"Student{i + 1}"
    marks = tuple(read_number(f"  Marks {s + 1} (0-100): ", float, 0, 100) for s in range(4))
    students += ((roll, name, marks),)

results = ()
for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    results += ((roll, name, total, percentage, grade(percentage)),)

print(f"\n{'Roll':<8}{'Name':<15}{'Total':>7}{'%':>8}{'Grade':>7}")
print("-" * 45)
for roll, name, total, percentage, letter in results:
    print(f"{roll:<8}{name:<15}{total:>7.1f}{percentage:>8.2f}{letter:>7}")

ranked = sorted(results, key=lambda r: r[3], reverse=True)
print(f"\nClass topper : {ranked[0][1]} ({ranked[0][3]:.2f}%)")
print(f"Lowest scorer: {ranked[-1][1]} ({ranked[-1][3]:.2f}%)")

for s in range(4):
    average = sum(marks[s] for _, _, marks in students) / n
    print(f"Subject {s + 1} average: {average:.2f}")

passed = 0
for _, _, marks in students:
    if all(m >= PASS_MARK for m in marks):
        passed += 1
print("Students passing all subjects:", passed)
print("Ranking:", tuple(r[1] for r in ranked))
