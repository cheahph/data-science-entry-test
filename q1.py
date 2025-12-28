
def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    # Check if both x and y are numeric (int or float)
    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        return -1

    # Swap using only x and y (no extra variables)
    x = x + y
    y = x - y
    x = x - y

    print("Swapped values:")
    print("x =", x)
    print("y =", y)


# Task 2: Invoke the function

# Scenario 1
result1 = swap("Apple", 10)
print("Return value:", result1)

print()

# Scenario 2
result2 = swap(9, 17)
print("Return value:", result2)
