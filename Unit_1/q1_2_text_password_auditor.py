# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 1
# Question: 1.2

import string

paragraph = input("Enter a paragraph: ").strip()
password = input("Enter a candidate password: ")

words = [w.strip(string.punctuation) for w in paragraph.split()]
words = [w for w in words if w]

normalised = paragraph.replace("!", ".").replace("?", ".")
sentences = [s for s in normalised.split(". ") if s.strip(" .")]

upper = sum(c.isupper() for c in paragraph)
lower = sum(c.islower() for c in paragraph)
digits = sum(c.isdigit() for c in paragraph)
spaces = sum(c.isspace() for c in paragraph)
special = sum(not c.isalnum() and not c.isspace() for c in paragraph)

palindromes = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]


def mask(token):
    """Mask emails and phone numbers, leave other words unchanged."""
    core = token.rstrip(".,;:!?")
    tail = token[len(core):]
    if "@" in core and "." in core.split("@")[-1]:
        user, domain = core.split("@", 1)
        return user[:2] + "*" * max(len(user) - 2, 1) + "@" + domain + tail
    if core.lstrip("+").replace("-", "").isdigit() and len(core) >= 10:
        return "*" * (len(core) - 4) + core[-4:] + tail
    return token


print("\n----- TEXT REPORT -----")
print("Words            :", len(words))
print("Sentences        :", len(sentences))
print("Uppercase        :", upper)
print("Lowercase        :", lower)
print("Digits           :", digits)
print("Special symbols  :", special)
print("Spaces           :", spaces)
print("Palindrome words :", palindromes or "None")
print("Reversed words   :", " ".join(w[::-1] for w in words))
print("Masked preview   :", " ".join(mask(t) for t in paragraph.split()))

rules = {
    "Length >= 10": len(password) >= 10,
    "Mixed case": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains digit": any(c.isdigit() for c in password),
    "Contains symbol": any(c in string.punctuation for c in password),
    "No spaces": bool(password) and " " not in password,
}

print("\n----- PASSWORD AUDIT -----")
for rule, passed in rules.items():
    print(f"{rule:<16}: {'PASS' if passed else 'FAIL'}")

score = sum(rules.values())
label = "Strong" if score == 5 else "Medium" if score >= 3 else "Weak"
print(f"Strength score  : {score}/5 ({label})")
