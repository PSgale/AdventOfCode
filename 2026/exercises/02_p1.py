from helpers import readFileLines

path_pattern = "roygbv"

# Calculates the distance from the current position to the specified color in the path pattern
def distanceTo(position, path_pattern, color, isDebug=False):
    if color not in path_pattern:
        return -1

    position_ = path_pattern.index(color) + 1
    distance = position_ - position if position_ > position else len(path_pattern) - position + position_

    if isDebug:
        print(f"Current position: {position}, New position to color '{color}': {position_}, Distance: {distance}")  

    return position_, distance

def calculate_distance_total(program, path_pattern, position, isDebug=False):
    distance_total = 0
    # Iterate through each color in the first line of the input file and calculate the distance to that color
    for i, color in enumerate(program):
        if isDebug:
            print(f"Calculating distance to color '{color}' from position {position}")
        
        (position_new, distance) = distanceTo(position, path_pattern, color, isDebug)
        distance_total += distance
        position = position_new

    if isDebug:
        print(f"Total distance: {distance_total}")

    return distance_total

def calculate_cheksum(filename, path_pattern, isDebug=False):
    # Set initial position to the first color in the path pattern
    position = path_pattern.index("r") + 1

    # Read program input from file
    program = readFileLines(filename)[0]

    if isDebug:
        print("Program from file:", program)

    distance_total = calculate_distance_total(program, path_pattern, position, isDebug)

    return distance_total



print("%%% Test 1 %%%")
value1 = calculate_cheksum("02_t1.txt", path_pattern, isDebug=False)

Expected = 16
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Test 2 %%%")
value1 = calculate_cheksum("02_t2.txt", path_pattern, isDebug=False)

Expected = 11
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Test 3 %%%")
value1 = calculate_cheksum("02_t3.txt", path_pattern, isDebug=False)

Expected = 30
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Test 4 %%%")
value1 = calculate_cheksum("02_t4.txt", path_pattern, isDebug=False)

Expected = 35
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Part 1 %%%")
value1 = calculate_cheksum("02_p1.txt", path_pattern, isDebug=False)

Expected = 3756
print("Result: ", value1)
assert value1 == Expected, "Not expected result."