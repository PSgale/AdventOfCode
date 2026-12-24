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

# Calculates the total distance for the given program and path pattern
def calculate_distance_total(program, path_pattern, position, isDebug=False):
    # Set initial position to the first color in the path pattern
    position = path_pattern.index("r") + 1

    program_dict = {x:program.count(x) for x in program}
    if isDebug:
        print("Program colors from file:", program_dict)

    distance_total = 0
    while program_dict.items():
        distance_highest = 0
        distance_highest_to = ""
        distance_highest_to_position = 0
        for color in program_dict.keys():
            (position_new, distance) = distanceTo(position, path_pattern, color, isDebug)
            if distance > distance_highest:
                distance_highest = distance
                distance_highest_to = color 
                distance_highest_to_position = position_new

        if isDebug:
            print(f"Highest distance: {distance_highest} to color '{distance_highest_to}'")
        position = distance_highest_to_position

        # Calculate the total distance by adding the highest distance and the number of times the color appears in the program minus one, multiplied by the length of the path pattern
        distance_total += distance_highest + (program_dict[distance_highest_to] - 1) * len(path_pattern)
        if isDebug:
            print(f"Total distance so far: {distance_total}")

        del program_dict[distance_highest_to]

    return distance_total

# Calculates the checksum for the given filename and path pattern
def calculate_cheksum(filename, path_pattern, isDebug=False):
    # Set initial position to the first color in the path pattern
    position = path_pattern.index("r") + 1

    # Read program input from file
    program = readFileLines(filename)[0]

    if isDebug:
        print("Program from file:", program)

    distance_total = calculate_distance_total(program, path_pattern, position, isDebug)

    return distance_total



print("%%% Test 5 %%%")
value1 = calculate_cheksum("02_t5.txt", path_pattern, isDebug=False)

Expected = 32
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Test 6 %%%")
value1 = calculate_cheksum("02_t6.txt", path_pattern, isDebug=False)

Expected = 33
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Test 7 %%%")
value1 = calculate_cheksum("02_t7.txt", path_pattern, isDebug=False)

Expected = 55
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Test 8 %%%")
value1 = calculate_cheksum("02_t8.txt", path_pattern, isDebug=False)

Expected = 103
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Part 2 %%%")
value1 = calculate_cheksum("02_p1.txt", path_pattern, isDebug=False)

Expected = 6247
print("Result: ", value1)
assert value1 == Expected, "Not expected result."