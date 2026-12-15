# Ask the user to enter five names.
names = []

for i in range(1, 6):
    name = input(f"Enter name {i}: ")
    names.append(name)

# Print the names in reverse order.
print("Names in reverse order:", names[::-1])

# Print the names alphabetically without changing the original list.
print("Names in alphabetical order:", sorted(names))
