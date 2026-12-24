from helpers import readFileLines

# Find all occurrences of '#' in each line and store their pairs of indices in a dictionary
def find_tree_pairs(lines, isDebug=False):
    j = 0
    pair_dict = {}
    for line in lines:
        i = 0
        i_list = []
        for char in line:
            if char == "#":
                if isDebug:
                    print(f"Line {j + 1}, Character {i + 1}: Found '#'")
                i_list.append(i)

            i += 1

        # Generate all unique pairs of indices where the first index is less than the second index
        result = [f"{a}_{b}:{abs(a-b)}" for a in i_list for b in i_list if a < b]
        if isDebug and result:
            print("Tree index list:", i_list)
            print(result)

        for pair in result:
            if pair not in pair_dict:
                pair_dict[pair] = [j]
            else:
                pair_dict[pair].append(j)

        j += 1

    return pair_dict

# Finds all unique squares in the pair dictionary
def find_squares(pair_dict, isDebug=False):
    squares = 0
    for pair, j_list in pair_dict.items():
        a_size = int(pair.split(":")[1])

        b_size_list = [abs(a-b) for a in j_list for b in j_list if a < b]
        b_size_dict = {x: b_size_list.count(x) for x in b_size_list }
        squares += b_size_dict.get(a_size, 0)

    return squares



# Calculates the checksum for the given filename
def calculate_cheksum(filename, isDebug=False):
    # Read program input from file
    lines = readFileLines(filename)

    # Find the dictionary of tree pairs made up of the indices of '#' characters in each line
    pair_dict = find_tree_pairs(lines, isDebug)
    if isDebug:
        print("Tree index pair dictionary:", pair_dict)

    # Find all unique squares in the pair dictionary by checking their size
    squares = find_squares(pair_dict, isDebug)
    if isDebug:
        print("Number of squares found:", squares)

    return squares


print("%%% Test 1 %%%")
value1 = calculate_cheksum("03_t1.txt", isDebug=False)

Expected = 1
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Test 2 %%%")
value1 = calculate_cheksum("03_t2.txt", isDebug=False)

Expected = 1
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Test 3 %%%")
value1 = calculate_cheksum("03_t3.txt", isDebug=False)

Expected = 2
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Test 4 %%%")
value1 = calculate_cheksum("03_t4.txt", isDebug=False)

Expected = 5
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Test 5 %%%")
value1 = calculate_cheksum("03_t5.txt", isDebug=False)

Expected = 30
print("Result: ", value1)
assert value1 == Expected, "Not expected result."

print("%%% Part 1 %%%")
value1 = calculate_cheksum("03_p1.txt", isDebug=False)

Expected = 320
print("Result: ", value1)
assert value1 == Expected, "Not expected result."
