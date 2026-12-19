# Name: Bittu Kumar
# Roll Number: RU-25-10412
# Unit: Unit 1 - Python Fundamentals, Strings & Tuples
# Question Number: 1.2 - Text Forensics & Password Policy Auditor

import string


def mask_sensitive_tokens(paragraph: str) -> str:
    """Create a masked preview by masking email addresses, phone digits, and long tokens."""
    masked_tokens: list[str] = []
    for raw_token in paragraph.split():
        leading = ""
        trailing = ""
        core = raw_token

        while core and core[0] in string.punctuation:
            leading += core[0]
            core = core[1:]
        while core and core[-1] in string.punctuation:
            trailing = core[-1] + trailing
            core = core[:-1]

        if "@" in core and "." in core.split("@", 1)[1]:
            local, domain = core.split("@", 1)
            visible = local[:2] if len(local) >= 2 else local[:1]
            masked_core = visible + "*" * max(3, len(local) - len(visible)) + "@" + domain
        elif core.isdigit() and len(core) >= 6:
            masked_core = "*" * (len(core) - 4) + core[-4:]
        elif len(core) >= 6 and core.isalpha():
            masked_core = core[0] + "*" * (len(core) - 2) + core[-1]
        else:
            masked_core = core

        masked_tokens.append(f"{leading}{masked_core}{trailing}")

    return " ".join(masked_tokens)


def analyze_paragraph(paragraph: str) -> dict:
    """Analyze paragraph text using string slicing and built-in string methods."""
    words = paragraph.split()
    sentence_count = sum(paragraph.count(sep) for sep in (".", "!", "?"))
    if sentence_count == 0 and paragraph.strip():
        sentence_count = 1

    uppercase_count = 0
    lowercase_count = 0
    digit_count = 0
    space_count = 0
    special_count = 0

    for ch in paragraph:
        if ch.isupper():
            uppercase_count += 1
        elif ch.islower():
            lowercase_count += 1
        elif ch.isdigit():
            digit_count += 1
        elif ch.isspace():
            space_count += 1
        else:
            special_count += 1

    cleaned_words = [w.strip(string.punctuation) for w in words]
    palindromes = [
        w for w in cleaned_words
        if len(w) > 1 and w.lower() == w.lower()[::-1]
    ]
    reversed_words = [w[::-1] for w in words]

    return {
        "word_count": len(words),
        "sentence_count": sentence_count,
        "uppercase": uppercase_count,
        "lowercase": lowercase_count,
        "digits": digit_count,
        "spaces": space_count,
        "special_symbols": special_count,
        "palindromes": palindromes,
        "reversed_words": reversed_words,
        "masked_preview": mask_sensitive_tokens(paragraph),
    }


def audit_password(password: str) -> tuple[int, dict[str, bool], str]:
    """Evaluate password against 5 security rules and assign a score out of 5."""
    rules = {
        "Length >= 10 characters": len(password) >= 10,
        "Mixed case (upper & lower)": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains at least one digit": any(c.isdigit() for c in password),
        "Contains at least one symbol": any((not c.isalnum()) and (not c.isspace()) for c in password),
        "Contains no spaces": " " not in password and not any(c.isspace() for c in password),
    }
    score = sum(1 for passed in rules.values() if passed)

    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    return score, rules, strength


def main() -> None:
    print("==================================================")
    print("   UNIT 1.2: TEXT FORENSICS & PASSWORD AUDITOR")
    print("==================================================")

    paragraph = input("Enter a multi-word paragraph: ").strip()
    if not paragraph:
        print("No paragraph entered. Using sample paragraph.")
        paragraph = (
            "Madam Bittu sent level 12 reports to bittu.kumar@rungta.org! "
            "Call 9876543210 for radar check."
        )

    password = input("Enter candidate password to audit: ")

    report = analyze_paragraph(paragraph)
    score, rules, strength = audit_password(password)

    print("\n--- Text Forensics Report ---")
    print(f"Word Count      : {report['word_count']}")
    print(f"Sentence Count  : {report['sentence_count']}")
    print(
        f"Characters      : Uppercase={report['uppercase']}, Lowercase={report['lowercase']}, "
        f"Digits={report['digits']}, Spaces={report['spaces']}, Special Symbols={report['special_symbols']}"
    )
    print(f"Palindrome Words: {report['palindromes'] if report['palindromes'] else 'None'}")
    print(f"Reversed Words  : {' '.join(report['reversed_words'])}")
    print(f"Masked Preview  : {report['masked_preview']}")

    print("\n--- Password Policy Audit ---")
    for rule_name, passed in rules.items():
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {rule_name}")
    print(f"Password Score  : {score}/5 ({strength})")


if __name__ == "__main__":
    main()
