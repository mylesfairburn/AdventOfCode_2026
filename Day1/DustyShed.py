with open('input.txt', 'r') as file:
    inputNums = [int(line.strip()) for line in file]

from collections import Counter
counted = Counter(inputNums)

mostCommon = counted.most_common(3)
result = 1
for tuple in mostCommon:
    result *= tuple[0]

print("Most common Ids multiplied = " + str(result))

sortedByMode = counted.most_common()
result = 1
for tuple in sortedByMode[-3:]:
    result *= tuple[0]

print("Least common Ids multiplied = " + str(result))