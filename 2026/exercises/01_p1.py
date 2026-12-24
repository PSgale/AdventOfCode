from helpers import readFileLines
from functools import reduce


# Calculates the most frequent numbers in the given list of lines and returns the top 3 most frequent numbers
def get_most_frequent_numbers(lines, isReverse, isDebug):
    num_frequency_dic = {}
    # Counting the frequency of each number in the list
    for a in lines:
        num_frequency_dic[a] = num_frequency_dic.get(a, 0) + 1

    # Debugging: Printing the frequency of each number
    if isDebug:
        for num, freq in num_frequency_dic.items():
            print(f"Number: {num}, Frequency: {freq}")

    # Sorting the dictionary by frequency in descending order
    num_frequency_list = sorted(num_frequency_dic.items(), key=lambda x: x[1], reverse=isReverse)

    # Debugging: Printing the top 3 most frequent numbers
    if isDebug:
        print(num_frequency_list[0:3])

    return num_frequency_list[0:3]

# Calculating the product of the top 3 most frequent numbers
def calculate_checksum(filename, isReverse=True, isDebug=False):
    lines = readFileLines(filename)
    num_frequency_list = get_most_frequent_numbers(lines, isReverse, isDebug)

    result = reduce(lambda x, y: x*y, [int(item[0]) for item in num_frequency_list[0:3]], 1)
    return result




print("%%% Test 1 %%%")
value1 = calculate_checksum("01_t1.txt", isDebug=False)

Expected = 186276
print("Result: ", value1)
assert value1 == Expected, "Not expected result."


print("%%% Part 1 %%%")
value1 = calculate_checksum("01_p1.txt", isDebug=False)

Expected = 273992372
print("Result: ", value1)
assert value1 == Expected, "Not expected result."


print("%%% Test 2 %%%")
value1 = calculate_checksum("01_t1.txt", isReverse=False, isDebug=False)

Expected = 193050
print("Result: ", value1)
assert value1 == Expected, "Not expected result."


print("%%% Part 2 %%%")
value1 = calculate_checksum("01_p1.txt", isReverse=False, isDebug=False)

Expected = 100606968
print("Result: ", value1)
assert value1 == Expected, "Not expected result."