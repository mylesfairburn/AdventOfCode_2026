with open('input.txt', 'r') as file:
    inputString = [line.strip() for line in file]

commandString = inputString[0]
pattern = 'roygbv'
totalDistance = 0

for command in commandString:
    currentDistance = pattern.index(command)
    actualDistance = 6 if currentDistance == 0 else currentDistance
    startSplit = pattern[actualDistance:]
    endSplit = pattern[:actualDistance]

    pattern = startSplit + endSplit
    totalDistance += actualDistance

print(totalDistance)

from collections import Counter

# hard coding it works - doesnt consider edge cases where one group of colours dont exist

totalR = commandString.count('r')
totalO = commandString.count('o')
totalY = commandString.count('y')
totalG = commandString.count('g')
totalB = commandString.count('b')
totalV = commandString.count('v')

maxDistance = 0
maxDistance += (totalR * 6) + 5
maxDistance += ((totalV - 1) * 6) + 5
maxDistance += ((totalB - 1) * 6) + 5
maxDistance += ((totalG - 1) * 6) + 5
maxDistance += ((totalY - 1) * 6) + 5
maxDistance += ((totalO - 1) * 6)

print(maxDistance)