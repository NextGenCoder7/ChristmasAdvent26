from collections import Counter

with open('IDs.txt', 'r') as file:
    numbers = [line.strip() for line in file]

frequencies = Counter(numbers)
most_3 = frequencies.most_common(3)
print(most_3)
print()
least_3 = frequencies.most_common()[:-4:-1]
print(least_3)