# ============================================================
# Name: Yash Raj Singh
# Roll Number: RU-25-11631
# Course: B.Tech Computer Science Engineering
# Unit: Unit 2
# Question: Q2.3
# Program: Fault-Tolerant Scientific Calculator & Logger
# ============================================================
"""Modular scientific calculator with exception handling and audit logging.

Supports arithmetic, power, square root, logarithm, and trigonometric
functions (in degrees) using the standard `math` module, with try-except-
else-finally error handling and a custom `NegativeSqrtError` exception.
"""

from datetime import datetime
import math
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


class NegativeSqrtError(Exception):
    """Custom exception raised when attempting square root of a negative number."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Division by zero is mathematically undefined.")
    return a / b


def power(base: float, exponent: float) -> float:
    result = math.pow(base, exponent)
    if math.isinf(result):
        raise OverflowError("Power operation result overflowed floating-point range.")
    return result


def square_root(value: float) -> float:
    if value < 0:
        raise NegativeSqrtError(f"Cannot compute real square root of negative number: {value}")
    return math.sqrt(value)


def logarithm(value: float, base: float = math.e) -> float:
    if value <= 0:
        raise ValueError(f"Logarithm argument must be positive (got {value}).")
    if base <= 0 or base == 1:
        raise ValueError(f"Logarithm base must be positive and not equal to 1 (got {base}).")
    return math.log(value, base)


def sine_deg(degrees: float) -> float:
    return math.sin(math.radians(degrees))


def cosine_deg(degrees: float) -> float:
    return math.cos(math.radians(degrees))


def tangent_deg(degrees: float) -> float:
    # Detect odd multiples of 90 degrees where tangent is undefined.
    if abs(degrees % 180 - 90) < 1e-9:
        raise ValueError(f"Tangent is undefined at {degrees} degrees (asymptote).")
    return math.tan(math.radians(degrees))


def format_history_entry(operation: str, expression: str, result: float) -> dict:
    """Create a structured in-memory history entry."""
    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "operation": operation,
        "expression": expression,
        "result": result,
    }


def display_history(history: list[dict]) -> None:
    """Display all recorded valid calculations."""
    if not history:
        print("\nCalculation history is currently empty.")
        return
    print("\n" + "=" * 72)
    print("CALCULATION HISTORY")
    print("=" * 72)
    for idx, entry in enumerate(history, start=1):
        print(
            f"{idx:>2}. [{entry['timestamp']}] {entry['operation']:<15} | "
            f"{entry['expression']} = {entry['result']:.6g}"
        )
    print("=" * 72)


def print_menu() -> None:
    """Print calculator menu options."""
    print("\n" + "-" * 56)
    print("SCIENTIFIC CALCULATOR MENU (Angles in Degrees)")
    print("-" * 56)
    print(" 1. Addition (+)")
    print(" 2. Subtraction (-)")
    print(" 3. Multiplication (*)")
    print(" 4. Division (/)")
    print(" 5. Power (a ^ b)")
    print(" 6. Square Root (sqrt)")
    print(" 7. Logarithm (log base b, default e)")
    print(" 8. Sine (sin in degrees)")
    print(" 9. Cosine (cos in degrees)")
    print("10. Tangent (tan in degrees)")
    print("11. Display History")
    print("12. Clear History")
    print("13. Exit")


def main() -> None:
    """Run the interactive fault-tolerant scientific calculator."""
    print("=" * 62)
    print("UNIT 2 - Q2.3: FAULT-TOLERANT SCIENTIFIC CALCULATOR & LOGGER")
    print("Student: Yash Raj Singh | Roll No: RU-25-11631")
    print("=" * 62)

    history: list[dict] = []

    while True:
        print_menu()
        try:
            choice = input("Choose an option (1-13): ").strip()
        except EOFError:
            print("\nExiting calculator (EOF reached).")
            break

        if choice == "11":
            display_history(history)
            continue
        if choice == "12":
            history.clear()
            print("Calculation history cleared.")
            continue
        if choice == "13":
            print(f"Exiting calculator. Total valid calculations logged: {len(history)}")
            break

        if choice not in {str(i) for i in range(1, 11)}:
            print("[Error] Invalid option. Please enter a number between 1 and 13.")
            continue

        audit_status = "FAILED"
        expression = ""
        op_name = ""
        result = 0.0

        try:
            if choice == "1":
                op_name = "Addition"
                a = float(input("Enter first number: ").strip())
                b = float(input("Enter second number: ").strip())
                expression = f"{a} + {b}"
                result = add(a, b)
            elif choice == "2":
                op_name = "Subtraction"
                a = float(input("Enter first number: ").strip())
                b = float(input("Enter second number: ").strip())
                expression = f"{a} - {b}"
                result = subtract(a, b)
            elif choice == "3":
                op_name = "Multiplication"
                a = float(input("Enter first number: ").strip())
                b = float(input("Enter second number: ").strip())
                expression = f"{a} * {b}"
                result = multiply(a, b)
            elif choice == "4":
                op_name = "Division"
                a = float(input("Enter dividend: ").strip())
                b = float(input("Enter divisor: ").strip())
                expression = f"{a} / {b}"
                result = divide(a, b)
            elif choice == "5":
                op_name = "Power"
                a = float(input("Enter base: ").strip())
                b = float(input("Enter exponent: ").strip())
                expression = f"{a} ^ {b}"
                result = power(a, b)
            elif choice == "6":
                op_name = "Square Root"
                a = float(input("Enter value: ").strip())
                expression = f"sqrt({a})"
                result = square_root(a)
            elif choice == "7":
                op_name = "Logarithm"
                a = float(input("Enter positive value: ").strip())
                base_raw = input("Enter base (blank for natural log e): ").strip()
                base = math.e if base_raw == "" else float(base_raw)
                base_label = "e" if base_raw == "" else str(base)
                expression = f"log_{base_label}({a})"
                result = logarithm(a, base)
            elif choice == "8":
                op_name = "Sine"
                deg = float(input("Enter angle in degrees: ").strip())
                expression = f"sin({deg} deg)"
                result = sine_deg(deg)
            elif choice == "9":
                op_name = "Cosine"
                deg = float(input("Enter angle in degrees: ").strip())
                expression = f"cos({deg} deg)"
                result = cosine_deg(deg)
            elif choice == "10":
                op_name = "Tangent"
                deg = float(input("Enter angle in degrees: ").strip())
                expression = f"tan({deg} deg)"
                result = tangent_deg(deg)

        except NegativeSqrtError as exc:
            print(f"[NegativeSqrtError] {exc}")
        except ZeroDivisionError as exc:
            print(f"[ZeroDivisionError] {exc}")
        except OverflowError as exc:
            print(f"[OverflowError] {exc}")
        except ValueError as exc:
            print(f"[ValueError] Invalid input or domain error: {exc}")
        else:
            audit_status = "SUCCESS"
            print(f"Result: {expression} = {result:.6g}")
            history.append(format_history_entry(op_name, expression, result))
        finally:
            print(f"[Audit Status] Operation={op_name or 'N/A'} | Status={audit_status} | HistoryCount={len(history)}")


if __name__ == "__main__":
    main()
