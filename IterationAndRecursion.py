# Name: Axel Cordova
# Course: CIS261
# Lab Title: Factorial (Iterative + Recursive)

def factorial_iterative(n: int) -> int:
    """Calculates n! using a for loop (iterative)."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def factorial_recursive(n: int) -> int:
    """Calculates n! using recursion."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)


def main() -> None:
    # Numbers shown in the sample screenshot
    numbers = [0, 5, 10, 25, 50, 100]

    print("Factorial results using an iterative function")
    for n in numbers:
        print(f"{n}! = {factorial_iterative(n)}")

    print()  # blank line

    print("Factorial results using a recursive function")
    for n in numbers:
        print(f"{n}! = {factorial_recursive(n)}")

    # Optional pause (similar to "Press any key to continue...")
    input("Press Enter to continue . . . ")


if __name__ == "__main__":
    main()