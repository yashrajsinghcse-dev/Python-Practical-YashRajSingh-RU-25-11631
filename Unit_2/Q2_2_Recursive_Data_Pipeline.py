# ============================================================
# Name: Yash Raj Singh
# Roll Number: RU-25-11631
# Course: B.Tech Computer Science Engineering
# Unit: Unit 2
# Question: Q2.2
# Program: Functional Data Pipeline & Recursive Toolkit
# ============================================================
"""Menu-driven functional data pipeline and recursive algorithm toolkit.

Demonstrates genuine recursion with base cases and depth safeguards,
positional/default/keyword arguments, local vs. global scope with a
global operation counter, and lambda/filter/map data pipelines.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Global operation counter to demonstrate global scope tracking.
TOTAL_OPERATIONS = 0

# Conservative recursion depth limits to prevent RecursionError on huge inputs.
MAX_FIB_TERMS = 35
MAX_FACTORIAL_N = 100
MAX_LIST_LENGTH = 500


def record_operation(label: str = "General Operation") -> int:
    """Increment the global operation counter and return local metadata.

    Demonstrates default arguments and global vs. local scope.
    """
    global TOTAL_OPERATIONS
    TOTAL_OPERATIONS += 1
    local_snapshot = TOTAL_OPERATIONS  # Local variable shadowing global state read.
    print(f"  [Audit] {label} | Global Operations Executed: {local_snapshot}")
    return local_snapshot


def fibonacci_recursive(n: int) -> int:
    """Return the n-th Fibonacci number recursively (0-indexed)."""
    if n < 0:
        raise ValueError("Fibonacci index must be non-negative.")
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def generate_fibonacci_sequence(terms: int) -> list[int]:
    """Generate the first `terms` numbers of the Fibonacci sequence."""
    if terms < 0:
        raise ValueError("Number of terms cannot be negative.")
    if terms > MAX_FIB_TERMS:
        raise ValueError(f"Number of terms capped at {MAX_FIB_TERMS} for safe recursion.")
    return [fibonacci_recursive(i) for i in range(terms)]


def factorial_recursive(n: int) -> int:
    """Compute n! recursively with explicit base case and input validation."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative integers.")
    if n > MAX_FACTORIAL_N:
        raise ValueError(f"Factorial input capped at {MAX_FACTORIAL_N} for safe recursion.")
    if n in (0, 1):
        return 1
    return n * factorial_recursive(n - 1)


def recursive_list_sum(values: list[int], index: int = 0) -> int:
    """Compute the sum of a list of integers recursively."""
    if len(values) > MAX_LIST_LENGTH:
        raise ValueError(f"List length capped at {MAX_LIST_LENGTH} for safe recursion.")
    if index >= len(values):
        return 0
    return values[index] + recursive_list_sum(values, index + 1)


def recursive_binary_search(sorted_values: list[int], target: int, low: int = 0, high: int | None = None) -> int:
    """Perform recursive binary search on a sorted list; returns index or -1."""
    if not sorted_values:
        return -1
    if high is None:
        high = len(sorted_values) - 1
    if low > high:
        return -1

    mid = (low + high) // 2
    if sorted_values[mid] == target:
        return mid
    if target < sorted_values[mid]:
        return recursive_binary_search(sorted_values, target, low, mid - 1)
    return recursive_binary_search(sorted_values, target, mid + 1, high)


def run_data_pipeline(numbers: list[int], discount_percent: float = 10.0) -> dict:
    """Run lambda + filter() + map() transformations on an integer list.

    Stages:
        1. Remove negative numbers.
        2. Extract even numbers from non-negative values.
        3. Apply a percentage discount using map() and lambda.
        4. Calculate squared values of the extracted even numbers.
    """
    if not (0.0 <= discount_percent <= 100.0):
        raise ValueError("Discount percentage must be between 0 and 100.")

    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discount_factor = 1.0 - (discount_percent / 100.0)
    discounted = list(map(lambda x: round(x * discount_factor, 2), evens))
    squared = list(map(lambda x: x * x, evens))

    return {
        "original": numbers,
        "non_negative": non_negative,
        "evens": evens,
        "discounted": discounted,
        "squared": squared,
        "discount_percent": discount_percent,
    }


def demonstrate_arguments_and_scope(name: str, role: str = "Student", *, institution: str = "RISU") -> str:
    """Demonstrate positional, default, keyword-only arguments, and local scope."""
    # Local scope variable (does not modify module-level globals).
    local_message = f"{name} | Role: {role} | Institution: {institution}"
    return local_message


def parse_int_list(prompt: str) -> list[int]:
    """Parse a space- or comma-separated list of integers from user input."""
    raw = input(prompt).strip()
    if not raw:
        return []
    tokens = [tok for tok in raw.replace(",", " ").split() if tok]
    values = []
    for token in tokens:
        values.append(int(token))
    return values


def print_menu() -> None:
    """Display the interactive menu options."""
    print("\n" + "-" * 58)
    print("UNIT 2 - Q2.2: FUNCTIONAL DATA PIPELINE & RECURSIVE TOOLKIT")
    print("-" * 58)
    print("1. Fibonacci Sequence (Recursive)")
    print("2. Factorial (Recursive)")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Functional Data Pipeline (lambda / filter / map)")
    print("6. Demonstrate Arguments & Scope (Positional/Default/Keyword)")
    print("7. View Global Operation Counter")
    print("8. Exit")


def main() -> None:
    """Run the menu-driven Functional Data Pipeline & Recursive Toolkit."""
    print("=" * 62)
    print("UNIT 2 - Q2.2: FUNCTIONAL DATA PIPELINE & RECURSIVE TOOLKIT")
    print("Student: Yash Raj Singh | Roll No: RU-25-11631")
    print("=" * 62)

    while True:
        print_menu()
        try:
            choice = input("Select an option (1-8): ").strip()
        except EOFError:
            print("\nExiting toolkit (EOF reached).")
            break

        try:
            if choice == "1":
                terms = int(input(f"Enter number of Fibonacci terms (0-{MAX_FIB_TERMS}): ").strip())
                seq = generate_fibonacci_sequence(terms)
                print(f"Fibonacci Sequence ({terms} terms): {seq}")
                record_operation("Fibonacci Sequence")

            elif choice == "2":
                n = int(input(f"Enter non-negative integer for factorial (0-{MAX_FACTORIAL_N}): ").strip())
                fact = factorial_recursive(n)
                print(f"{n}! = {fact}")
                record_operation("Factorial")

            elif choice == "3":
                nums = parse_int_list("Enter integers separated by spaces or commas (blank for empty): ")
                total = recursive_list_sum(nums)
                print(f"Input List     : {nums}")
                print(f"Recursive Sum  : {total}")
                record_operation("Recursive List Sum")

            elif choice == "4":
                nums = parse_int_list("Enter integers (will be sorted automatically): ")
                if not nums:
                    print("Input list is empty. Binary search cannot locate any element.")
                    record_operation("Binary Search (Empty List)")
                    continue
                sorted_nums = sorted(nums)
                target = int(input("Enter target integer to search: ").strip())
                idx = recursive_binary_search(sorted_nums, target)
                print(f"Sorted List    : {sorted_nums}")
                if idx != -1:
                    print(f"Target {target} found at sorted index {idx}.")
                else:
                    print(f"Target {target} not found in list.")
                record_operation("Recursive Binary Search")

            elif choice == "5":
                nums = parse_int_list("Enter integers (include negatives/evens/odds): ")
                discount_raw = input("Enter discount percentage (default 10): ").strip()
                discount = float(discount_raw) if discount_raw else 10.0
                # Demonstrates keyword argument call.
                result = run_data_pipeline(numbers=nums, discount_percent=discount)
                print("\n--- Pipeline Transformation Stages ---")
                print(f"0. Original List              : {result['original']}")
                print(f"1. Non-Negative (filter)      : {result['non_negative']}")
                print(f"2. Even Numbers (filter)      : {result['evens']}")
                print(f"3. Discounted ({result['discount_percent']:.1f}%) (map)  : {result['discounted']}")
                print(f"4. Squared Values (map)       : {result['squared']}")
                record_operation(label="Functional Data Pipeline")

            elif choice == "6":
                # Positional, default, and keyword arguments demonstrated explicitly.
                demo1 = demonstrate_arguments_and_scope("Yash Raj Singh")
                demo2 = demonstrate_arguments_and_scope("Yash Raj Singh", role="CSE Scholar", institution="RISU")
                print(f"Default Arg Call : {demo1}")
                print(f"Keyword Arg Call : {demo2}")
                record_operation(label="Scope & Arguments Demo")

            elif choice == "7":
                print(f"Total Global Operations Executed So Far: {TOTAL_OPERATIONS}")

            elif choice == "8":
                print(f"Goodbye! Final Global Operations Executed: {TOTAL_OPERATIONS}")
                break

            else:
                print("[Error] Invalid choice. Please select an option from 1 to 8.")

        except ValueError as exc:
            print(f"[Validation Error] {exc}")
        except RecursionError:
            print("[Error] Recursion depth limit exceeded. Use smaller inputs.")


if __name__ == "__main__":
    main()
