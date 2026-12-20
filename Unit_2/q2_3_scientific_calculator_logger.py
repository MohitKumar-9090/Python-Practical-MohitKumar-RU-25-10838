# Name: Mohit Kumar | Roll Number: RU-25-10838 | Unit: 2 | Question Number: 2.3
"""Fault-tolerant scientific calculator with an in-memory audit history."""

import math
from datetime import datetime


class NegativeSqrtError(ValueError):
    """Raised when a square-root request has a negative operand."""


def get_number(prompt: str) -> float:
    """Read one floating-point number."""
    return float(input(prompt).strip())


def evaluate(choice: str) -> tuple[str, float]:
    """Calculate a selected operation and return its display expression/result."""
    if choice in {"1", "2", "3", "4", "5"}:
        first = get_number("First number: ")
        second = get_number("Second number: ")
        if choice == "1":
            return f"{first} + {second}", first + second
        if choice == "2":
            return f"{first} - {second}", first - second
        if choice == "3":
            return f"{first} * {second}", first * second
        if choice == "4":
            return f"{first} / {second}", first / second
        return f"{first} ** {second}", math.pow(first, second)

    if choice == "6":
        number = get_number("Number for square root: ")
        if number < 0:
            raise NegativeSqrtError("Cannot calculate the square root of a negative number.")
        return f"sqrt({number})", math.sqrt(number)
    if choice == "7":
        number = get_number("Positive number for natural log: ")
        return f"log({number})", math.log(number)
    if choice == "8":
        angle = get_number("Angle in degrees: ")
        kind = input("Choose sin, cos, or tan: ").strip().lower()
        radians = math.radians(angle)
        if kind == "sin":
            return f"sin({angle} degrees)", math.sin(radians)
        if kind == "cos":
            return f"cos({angle} degrees)", math.cos(radians)
        if kind == "tan":
            return f"tan({angle} degrees)", math.tan(radians)
        raise ValueError("Trigonometric function must be sin, cos, or tan.")
    raise ValueError("Choose a listed operation.")


def print_menu() -> None:
    """Display the calculator operation menu."""
    print("\n=== Scientific Calculator ===")
    print("1.Add  2.Subtract  3.Multiply  4.Divide  5.Power")
    print("6.Sqrt  7.Logarithm  8.Trigonometry  9.History  0.Exit")


def main() -> None:
    """Run an exception-safe calculator session."""
    history: list[dict[str, str | float]] = []
    while True:
        print_menu()
        choice = input("Operation: ").strip()
        if choice == "0":
            print("Calculator session closed.")
            break
        if choice == "9":
            if not history:
                print("No valid calculations recorded.")
            for entry in history:
                print(f"{entry['time']} | {entry['expression']} = {entry['result']}")
            continue

        try:
            expression, result = evaluate(choice)
        except NegativeSqrtError as error:
            print(f"NegativeSqrtError: {error}")
        except ZeroDivisionError:
            print("ZeroDivisionError: division by zero is not permitted.")
        except OverflowError:
            print("OverflowError: result is outside the supported numeric range.")
        except ValueError as error:
            print(f"ValueError: {error}")
        else:
            entry = {
                "time": datetime.now().strftime("%H:%M:%S"),
                "expression": expression,
                "result": result,
            }
            history.append(entry)
            print(f"Result: {expression} = {result}")
        finally:
            print(f"Audit status: {len(history)} valid calculation(s) in memory.")


if __name__ == "__main__":
    main()
