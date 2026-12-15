# Start with ten integers.
numbers = [12, 7, 24, 31, 8, 16, 23, 42, 5, 10]

# Build a new list containing only even numbers.
even_numbers = []
for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

# Print both lists.
print("Original list:", numbers)
print("Even numbers:", even_numbers)
