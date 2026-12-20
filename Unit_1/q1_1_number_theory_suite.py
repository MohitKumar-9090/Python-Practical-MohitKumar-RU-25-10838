# Name: Mohit Kumar | Roll Number: RU-25-10838 | Unit: 1 | Question Number: 1.1
"""Menu-driven number theory and pattern demonstration."""


def read_integer(prompt: str) -> int:
    """Read an integer using explicit type casting and validation."""
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Please enter a valid whole number.")


def is_prime(number: int) -> bool:
    """Return whether number is prime."""
    if number < 2:
        return False
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


def prime_factors(number: int) -> list[int]:
    """Return the prime factors of a non-zero integer."""
    factors: list[int] = []
    value = abs(number)
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors.append(divisor)
            value //= divisor
        divisor += 1
    if value > 1:
        factors.append(value)
    return factors


def gcd_and_lcm(first: int, second: int) -> tuple[int, int]:
    """Calculate GCD with modulo and LCM with multiplication/division operators."""
    a, b = abs(first), abs(second)
    while b != 0:
        a, b = b, a % b
    gcd_value = a
    lcm_value = 0 if gcd_value == 0 else abs(first * second) // gcd_value
    return gcd_value, lcm_value


def numeric_pyramid(rows: int) -> None:
    """Print a nested-loop numeric pyramid."""
    if rows <= 0:
        print("Rows must be positive.")
        return
    for row in range(1, rows + 1):
        for _ in range(rows - row):
            print(" ", end="")
        for number in range(1, row + 1):
            print(number, end="")
        for number in range(row - 1, 0, -1):
            print(number, end="")
        print()


def main() -> None:
    """Run the interactive suite."""
    while True:
        print("\n=== Number Theory & Pattern Suite ===")
        print("1. Prime check and prime factors")
        print("2. Armstrong and palindrome check")
        print("3. GCD and LCM")
        print("4. Nested-loop numeric pyramid")
        print("5. Future option placeholder")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            number = read_integer("Enter an integer: ")
            if number in (0, 1, -1):
                print(f"{number} has no prime factorization.")
            else:
                print(f"Prime: {'Yes' if is_prime(abs(number)) else 'No'}")
                print(f"Prime factors: {prime_factors(number)}")
        elif choice == "2":
            number = read_integer("Enter a non-negative integer: ")
            if number < 0:
                print("Armstrong verification requires a non-negative integer.")
                continue
            text = str(number)
            power = len(text)
            armstrong_total = sum(int(digit) ** power for digit in text)
            print(f"Armstrong: {'Yes' if armstrong_total == number else 'No'}")
            print(f"Palindrome: {'Yes' if text == text[::-1] else 'No'}")
        elif choice == "3":
            first = read_integer("Enter first integer: ")
            second = read_integer("Enter second integer: ")
            gcd_value, lcm_value = gcd_and_lcm(first, second)
            print(f"GCD = {gcd_value}; LCM = {lcm_value}")
        elif choice == "4":
            numeric_pyramid(read_integer("Enter number of rows: "))
        elif choice == "5":
            pass  # Placeholder for a future number-system conversion feature.
            print("Future option reserved; no operation has been added yet.")
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Please select 0 through 5.")
            continue


if __name__ == "__main__":
    main()
