
# Name: Dan Justin C. Ferrer
# Section: IV-BSIT-B
# Activity: P6 - Recursion Toolkit
# Date: December 5, 2026


def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n == 0 or n == 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


def search(items, target):
    if not items:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)

#Main Program
while True:
    print("\n===== RECURSION TOOLKIT - Dan Justin C. Ferrer=====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of Numbers")
    print("4. Search in List")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        try:
            n = int(input("Enter a number: "))

            if n < 0:
                print("Please enter a non-negative number.")
            else:
                print("Factorial:", factorial(n))

        except ValueError:
            print("Invalid input! Please enter a number.")

    elif choice == "2":
        try:
            n = int(input("Enter the number of terms: "))

            if n < 0:
                print("Please enter a non-negative number.")
            else:
                print("Fibonacci number:", fibonacci(n))

                print("First", n, "terms of Fibonacci sequence:")
                for i in range(n):
                    print(fibonacci(i), end=" ")

                print()

        except ValueError:
            print("Invalid input! Please enter a number.")

    elif choice == "3":
        try:
            n = int(input("Enter a number: "))

            if n < 0:
                print("Please enter a non-negative number.")
            else:
                print("Sum:", sum_numbers(n))

        except ValueError:
            print("Invalid input! Please enter a number.")

    elif choice == "4":
        items = input("Enter list items separated by commas: ").split(",")
        target = input("Enter the value to search: ")

        result = search(items, target)

        print("Search Result:", result)

    elif choice == "5":
        print("\nProgram closed.")
        break

    else:
        print("Invalid choice! Please try again.")