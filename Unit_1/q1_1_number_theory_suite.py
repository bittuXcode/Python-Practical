# Name: Bittu Kumar
# Roll Number: RU-25-10412
# Unit: Unit 1 - Python Fundamentals, Strings & Tuples
# Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite

def read_positive_int(prompt: str) -> int | None:
    """Read an input string, cast it explicitly to int, and validate > 0."""
    raw = input(prompt).strip()
    try:
        # Explicit type casting via float -> int check avoids silent truncation.
        num_float = float(raw)
        if not num_float.is_integer():
            print("Error: Please enter a whole integer (no decimals).")
            return None
        value = int(num_float)
        if value <= 0:
            print("Error: Number must be a positive integer (> 0).")
            return None
        return value
    except ValueError:
        print("Error: Invalid numeric input. Please enter digits only.")
        return None


def prime_check_and_factors(n: int) -> tuple[bool, list[int]]:
    """Return primality status and list of prime factors for n."""
    if n < 2:
        return False, []

    factors: list[int] = []
    temp = n
    divisor = 2
    while divisor * divisor <= temp:
        while temp % divisor == 0:
            factors.append(divisor)
            temp //= divisor
        divisor += 1
    if temp > 1:
        factors.append(temp)

    is_prime = len(factors) == 1 and factors[0] == n
    return is_prime, factors


def is_armstrong(n: int) -> bool:
    """Check whether n equals the sum of its digits raised to the power of digit count."""
    digits_str = str(n)
    power = len(digits_str)
    total = 0
    for ch in digits_str:
        total += int(ch) ** power
    return total == n


def is_palindrome(n: int) -> bool:
    """Check whether integer n reads the same forwards and backwards."""
    original = n
    reversed_num = 0
    temp = n
    while temp > 0:
        digit = temp % 10
        reversed_num = reversed_num * 10 + digit
        temp //= 10
    return original == reversed_num


def compute_gcd_lcm(a: int, b: int) -> tuple[int, int]:
    """Calculate GCD (Euclidean modulo operator) and LCM using arithmetic operators."""
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    return gcd, lcm


def print_numeric_pyramid(rows: int) -> None:
    """Print a centered numeric palindrome pyramid using nested for-loops."""
    print(f"\n--- Numeric Pyramid ({rows} rows) ---")
    for row in range(1, rows + 1):
        # Leading spaces for centering
        for _ in range(rows - row):
            print("  ", end="")
        # Ascending numbers
        for num in range(1, row + 1):
            print(f"{num} ", end="")
        # Descending numbers
        for num in range(row - 1, 0, -1):
            print(f"{num} ", end="")
        print()


def main() -> None:
    print("==============================================")
    print("   UNIT 1.1: NUMBER THEORY & PATTERN SUITE")
    print("==============================================")

    while True:
        print("\nMenu:")
        print("1. Prime Factors & Prime Check")
        print("2. Armstrong & Palindrome Verification")
        print("3. GCD & LCM Calculation")
        print("4. Nested-Loop Numeric Pyramid Pattern")
        print("5. Future Module (Reserved Placeholder)")
        print("6. Exit")

        choice = input("Enter choice (1-6): ").strip()

        if choice not in {"1", "2", "3", "4", "5", "6"}:
            print("Invalid menu choice! Re-prompting...")
            continue

        if choice == "1":
            n = read_positive_int("Enter a positive integer: ")
            if n is None:
                continue
            is_prime, factors = prime_check_and_factors(n)
            print(f"Number: {n}")
            print(f"Prime Status : {'Prime' if is_prime else 'Not Prime'}")
            print(f"Prime Factors: {factors if factors else 'None (number < 2)'}")

        elif choice == "2":
            n = read_positive_int("Enter a positive integer: ")
            if n is None:
                continue
            print(f"Number: {n}")
            print(f"Armstrong Number : {'Yes' if is_armstrong(n) else 'No'}")
            print(f"Palindrome Number: {'Yes' if is_palindrome(n) else 'No'}")

        elif choice == "3":
            a = read_positive_int("Enter first positive integer : ")
            if a is None:
                continue
            b = read_positive_int("Enter second positive integer: ")
            if b is None:
                continue
            gcd, lcm = compute_gcd_lcm(a, b)
            print(f"GCD({a}, {b}) = {gcd}")
            print(f"LCM({a}, {b}) = {lcm}")

        elif choice == "4":
            rows = read_positive_int("Enter number of pyramid rows (1-9): ")
            if rows is None or rows > 9:
                print("Please choose rows between 1 and 9 for neat formatting.")
                continue
            print_numeric_pyramid(rows)

        elif choice == "5":
            # Explicit placeholder using `pass` as required for future expansion.
            pass
            print("Option 5 is reserved for a future feature (placeholder via 'pass').")

        else:
            print("Exiting Number Theory Suite. Goodbye!")
            break


if __name__ == "__main__":
    main()
