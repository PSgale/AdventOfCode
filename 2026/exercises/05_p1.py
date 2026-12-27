from helpers import readFileLines
import re


## Operations
# Convert number to Octal representation
def switchToOct(number):
    return int(str(oct(number)[2:]))

# Remove last digit
def backSpace(number):
    return 0 if number == 0 or number < 10 else int(str(number)[:-1])

def replaceDigitAtoB(number, digitA, digitB):
    return int(str(number).replace(str(digitA), str(digitB)))

def divideByA(number, digitA):
    return 0 if number == 0 else number // digitA

def multiplyByA(number, digitA):
    return 0 if number == 0 else number * digitA

def appendA(number, digitA):
    return digitA if number == 0 else int(str(number) + str(digitA))

# Apply operation to number
def applyOperation(number, operation, isDebug = False):
    if operation == 'bksp':
        number = backSpace(number)
    elif operation == 'oct':
        number = switchToOct(number)
    elif "->" in operation:
        operands = operation.split("->")
        number = replaceDigitAtoB(number, int(operands[0]), int(operands[1]))
    elif "/" in operation:
        number = divideByA(number, int(operation.replace("/", "")))
    elif "*" in operation:
        number = multiplyByA(number, int(operation.replace("*", "")))
    else:
        number = appendA(number, int(operation))

    return number

def applyOperation_Recursive(number, operations_list, operations_results_dict, depth, isDebug=False):
    depth += 1

    if depth == 4:
        # Record result of third operation
        if number not in operations_results_dict:
            operations_results_dict[number] = [depth]
        else:
            operations_results_dict[number].append(depth)
    else:   
        # Process next operation 
        for operation in operations_list:
            number_new = applyOperation(number, operation)
            if isDebug:
                print(f'Number = {number_new} after operation: {operation} in depth - {depth}')

            applyOperation_Recursive(number_new, operations_list, operations_results_dict, depth, isDebug) 


# Calculates the checksum for the given filename
def calculate_cheksum(filename, isDebug=False):

    lines = readFileLines(filename)

    regex = r"\[(.{1,4})\]"
    operations_list = re.findall(regex, lines[0])

    number = 0
    operations_results_dict = {}
    applyOperation_Recursive(number, operations_list, operations_results_dict, 0, isDebug)

    results_total = 0
    for key, value in operations_results_dict.items(): 
        if isDebug:
            print(key, value)
        results_total += key

    return results_total



print("%%% Test 1 %%%")
value1 = calculate_cheksum("05_t1.txt", isDebug=False)

Expected = 4268
print("Result: ", value1)
assert value1 == Expected, "Not expected result." 

print("%%% Part 1 %%%")
value1 = calculate_cheksum("05_p1.txt", isDebug=False)

Expected = 20946
print("Result: ", value1)
assert value1 == Expected, "Not expected result." 