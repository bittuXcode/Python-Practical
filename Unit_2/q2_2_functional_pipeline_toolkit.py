# Name: Bittu Kumar
# Roll Number: RU-25-10412
# Unit: Unit 2 - Python Collections, Modules & Functions
# Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit

# Global counter tracking total operations executed across the session.
TOTAL_OPERATIONS = 0


def record_operation(op_name: str) -> None:
    """Demonstrate global keyword vs local variable scope."""
    global TOTAL_OPERATIONS
    local_note = f"Executed '{op_name}'"
    TOTAL_OPERATIONS += 1
    print(f"[Scope Tracker] {local_note} | Local var id={id(local_note)} | Global TOTAL_OPERATIONS={TOTAL_OPERATIONS}")


def recursive_fibonacci(n: int) -> int:
    """Return the n-th Fibonacci number recursively (0-indexed)."""
    if n <= 1:
        return n
    return recursive_fibonacci(n - 1) + recursive_fibonacci(n - 2)


def fibonacci_sequence(count: int) -> list[int]:
    """Generate first `count` Fibonacci numbers using recursion."""
    return [recursive_fibonacci(i) for i in range(count)]


def recursive_factorial(n: int) -> int:
    """Compute n! recursively."""
    if n <= 1:
        return 1
    return n * recursive_factorial(n - 1)


def recursive_list_sum(nums: list[float]) -> float:
    """Compute sum of numeric list recursively."""
    if not nums:
        return 0.0
    return nums[0] + recursive_list_sum(nums[1:])


def recursive_binary_search(sorted_nums: list[int], target: int, low: int, high: int) -> int:
    """Return index of target in sorted_nums via recursion, or -1 if absent."""
    if low > high:
        return -1
    mid = (low + high) // 2
    if sorted_nums[mid] == target:
        return mid
    if target < sorted_nums[mid]:
        return recursive_binary_search(sorted_nums, target, low, mid - 1)
    return recursive_binary_search(sorted_nums, target, mid + 1, high)


def compute_price_summary(
    price: float,
    discount_pct: float = 10.0,
    tax_pct: float = 18.0,
    currency: str = "Rs.",
) -> str:
    """Demonstrate default arguments and keyword arguments with local scope."""
    discounted = price * (1 - discount_pct / 100.0)
    final_amount = discounted * (1 + tax_pct / 100.0)
    return (
        f"Base={currency}{price:.2f}, Discount={discount_pct:.1f}%, "
        f"Tax={tax_pct:.1f}% -> Final={currency}{final_amount:.2f}"
    )


def run_functional_pipeline(raw_values: list[int], discount_pct: float = 10.0) -> dict[str, list]:
    """Clean negative numbers, filter evens, and apply discount/square transformations using lambda/filter/map."""
    non_negative = list(filter(lambda x: x >= 0, raw_values))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * (1 - discount_pct / 100.0), 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return {
        "original": raw_values,
        "non_negative": non_negative,
        "evens": evens,
        "discounted": discounted,
        "squared": squared,
    }


def parse_int_list(prompt: str) -> list[int] | None:
    """Parse space-separated integers safely."""
    raw = input(prompt).strip()
    if not raw:
        print("Error: List cannot be empty.")
        return None
    try:
        return [int(token) for token in raw.replace(",", " ").split()]
    except ValueError:
        print("Error: Please enter valid integers separated by spaces.")
        return None


def main() -> None:
    print("=======================================================")
    print("   UNIT 2.2: FUNCTIONAL PIPELINE & RECURSIVE TOOLKIT")
    print("=======================================================")

    while True:
        print("\nMenu:")
        print("1. Recursive Toolkit (Fibonacci, Factorial, List Sum, Binary Search)")
        print("2. Default, Keyword Arguments & Scope Demonstration")
        print("3. Lambda / Filter / Map Transformation Pipeline")
        print("4. View Global Operations Count & Exit")

        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            try:
                fib_n = int(input("Enter Fibonacci terms count (0-20): ").strip())
                fact_n = int(input("Enter integer for factorial (0-15): ").strip())
            except ValueError:
                print("Error: Please enter valid integers.")
                continue

            if fib_n < 0 or fib_n > 20 or fact_n < 0 or fact_n > 15:
                print("Error: Inputs out of supported range.")
                continue

            nums = parse_int_list("Enter space-separated integers for sum & binary search: ")
            if nums is None:
                continue

            try:
                target = int(input("Enter target integer to binary-search: ").strip())
            except ValueError:
                print("Error: Target must be an integer.")
                continue

            sorted_nums = sorted(nums)
            idx = recursive_binary_search(sorted_nums, target, 0, len(sorted_nums) - 1)
            print(f"\nFibonacci ({fib_n} terms) : {fibonacci_sequence(fib_n)}")
            print(f"Factorial ({fact_n}!)     : {recursive_factorial(fact_n)}")
            print(f"Recursive List Sum    : {recursive_list_sum([float(x) for x in nums]):.2f}")
            print(f"Sorted List           : {sorted_nums}")
            print(f"Binary Search Result  : {'Found at index ' + str(idx) if idx != -1 else 'Not found'}")
            record_operation("Recursive Toolkit")

        elif choice == "2":
            print("\n--- Default & Keyword Arguments Demo ---")
            print("Default args       :", compute_price_summary(1000.0))
            print("Custom keyword args:", compute_price_summary(price=2500.0, tax_pct=12.0, discount_pct=20.0))
            record_operation("Scope & Arguments Demo")

        elif choice == "3":
            nums = parse_int_list("Enter integers (include negatives, positives, evens, odds): ")
            if nums is None:
                continue
            try:
                disc = float(input("Enter discount % for pipeline (e.g. 15): ").strip())
            except ValueError:
                print("Error: Discount must be numeric.")
                continue

            pipeline = run_functional_pipeline(nums, discount_pct=disc)
            print("\n--- Functional Pipeline Results ---")
            print(f"1. Raw Input           : {pipeline['original']}")
            print(f"2. Cleaned (>= 0)      : {pipeline['non_negative']}")
            print(f"3. Evens Extracted     : {pipeline['evens']}")
            print(f"4. Discounted ({disc:.1f}%) : {pipeline['discounted']}")
            print(f"5. Squared Values      : {pipeline['squared']}")
            record_operation("Functional Pipeline")

        elif choice == "4":
            print(f"\nTotal operations executed in session (global): {TOTAL_OPERATIONS}")
            print("Exiting Toolkit. Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1-4.")


if __name__ == "__main__":
    main()
