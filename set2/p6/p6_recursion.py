# Full Name: Harold Canilang
# Section: IV-BSIT-A
# Activity Code: p6_recursion
# Date: November 21, 2026

# Base case: Kapag n == 1, ibabalik ang 1.
# Recursive call: Minumultiply ang n sa factorial ng n - 1.
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Base case: Kapag n == 0 or n == 1, ibabalik ang n.
# Recursive call: Pinagsasama ung previous two Fibonacci numbers.
def fibonacci(n):
    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: Kapag n == 0, ibabalik ang 0.
# Recursive call: Ina-add ang n sa sum ng n - 1.
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


# Base case: Kapag wala nang items na natitira, ibabalik ang False.
# Recursive call: Chine-check ung next item hanggang mahanap ang target.
def search(items, target):
    if len(items) == 0:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


# Main menu
while True:
    print("\n===== RECURSION PROGRAM =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of Numbers")
    print("4. Search in List")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            number = int(input("Enter a number: "))

            if number < 0:
                print("Please enter a non-negative number.")
            else:
                print("Factorial:", factorial(number))

        elif choice == 2:
            number = int(input("Enter the number of terms: "))

            if number < 0:
                print("Please enter a non-negative number.")
            else:
                print("Fibonacci number:", fibonacci(number - 1) if number > 0 else "No terms")
                print("Fibonacci sequence:")

                # Display the first n terms
                for index in range(number):
                    print(fibonacci(index), end=" ")

                print()

        elif choice == 3:
            number = int(input("Enter a number: "))

            if number < 0:
                print("Please enter a non-negative number.")
            else:
                print("Sum:", sum_numbers(number))

        elif choice == 4:
            items = input("Enter numbers separated by spaces: ").split()
            target = input("Enter the number to search: ")

            print("Found:", search(items, target))

        elif choice == 5:
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please select 1-5.")

    except ValueError:
        print("Invalid input. Please enter a valid number.")
