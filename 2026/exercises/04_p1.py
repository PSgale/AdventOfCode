import string

from helpers import gcd, readFileLines

# Function that constructs a pattern of a given length from a barcode string
def getPatternWithLength(pattern_length, barcode, isDebug=False):
    if pattern_length <= 0:
        return ""

    pattern = []
    for posInPattern in range(1, pattern_length  + 1):
        pattern_chars = set([char for pos, char in enumerate(barcode) if pos % pattern_length == posInPattern - 1 and char != '?'])
        if isDebug:
            print(f"Pattern characters at position {posInPattern}: {pattern_chars} in barcode '{barcode}'")

        if len(set(pattern_chars)) > 1:
            return ""
        else:
            pattern.append(pattern_chars.pop() if pattern_chars else '?')

    if isDebug:
        print(f"Constructed pattern: {pattern} for barcode '{barcode}' with pattern length {pattern_length}")

    return ''.join(pattern)

# Function that finds the shortest repeating pattern in a barcode string            
def getPattern(barcode, isDebug=False):

    for pattern_length in range(1, len(barcode) + 1):
        result = getPatternWithLength(pattern_length, barcode, isDebug)
        if result != "":
            return result
    return ""

# Calculates the checksum for the given filename
def calculate_cheksum(filename, isDebug=False):
    # Read program input from file
    lines = readFileLines(filename)

    pattern_length_total = 0
    for barcode in lines:
        pattern = getPattern(barcode, isDebug)
        pattern_length_total += len(pattern)

    return pattern_length_total

 
print("%%% Test 1 %%%")
value1 = calculate_cheksum("04_t1.txt", isDebug=False)

Expected = 16
print("Result: ", value1)
assert value1 == Expected, "Not expected result."       

print("%%% Part 1 %%%")
value1 = calculate_cheksum("04_p1.txt", isDebug=False)

Expected = 7971
print("Result: ", value1)
assert value1 == Expected, "Not expected result."  