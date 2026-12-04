with open('input.txt', 'r') as file:
    inputString = [line.strip() for line in file]

def FindInstructionLength(inputArray):
    totalInstructions = 0
    for row in inputArray:
        passed = False
        for testLength in range(1, len(row) + 1):
            testPattern = ['?'] * testLength

            passed = True
            for i, char in enumerate(row):
                if char == '?':
                    continue

                slot = i % testLength
                if testPattern[slot] == '?':
                    testPattern[slot] = char
                elif testPattern[slot] != char:
                    passed = False
                    break

            if passed:
                break

        totalInstructions += testLength

    return totalInstructions

print("Part 1: "+ str(FindInstructionLength(inputString)))

longBarcodeString = ''.join(inputString)

print("Part 2: "+ str(FindInstructionLength([longBarcodeString])))
