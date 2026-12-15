# Ask the user to enter five quiz scores.
scores = []

for i in range(1, 6):
    score = float(input(f"Enter quiz score {i}: "))
    scores.append(score)

# Sort and analyze the scores.
scores.sort()

print(f"Highest score: {scores[-1]:g}")
print(f"Lowest score: {scores[0]:g}")
print(f"Average: {sum(scores) / len(scores):.1f}")
