from helpers import readFileLines


# Load adjacent nodes to dictionary
def createAdjacentDict(lines, isDebug=False):
    adjacent_node_dict_ = {}

    for line in lines:

        node_from, nodes_to = line.split("-")
        for node_to in nodes_to.split(","):

            # Add node_to to dict values
            if node_from not in adjacent_node_dict_:
                adjacent_node_dict_[node_from] = [node_to]
            else:
                adjacent_node_dict_[node_from].append(node_to)

            # Add node_from to dict values
            if node_to not in adjacent_node_dict_:
                adjacent_node_dict_[node_to] = [node_from]
            else:
                adjacent_node_dict_[node_to].append(node_from)            

    if isDebug:
        print(adjacent_node_dict_)

    return adjacent_node_dict_


def removeOuterNodes(adjacent_node_dict, isDebug=False):
    removed_node_list = []

    # Identify outer nodes
    for node in adjacent_node_dict.keys():
        if len(adjacent_node_dict[node]) < 4:
            removed_node_list.append(node)

    # Remove outer nodes
    for node in removed_node_list:
        del adjacent_node_dict[node]

    # Eliminate removed nodes
    for node in adjacent_node_dict.keys():
        adjacent_node_dict[node] = [x for x in adjacent_node_dict[node] if x not in removed_node_list] 
    
    if isDebug:
        print(f"Removed node list: {removed_node_list}")
        print(f"Adjacent node list: {adjacent_node_dict}")


# Calculates the checksum for the given filename
def calculate_cheksum(filename, isDebug=False):

    lines = readFileLines(filename)

    adjacent_node_dict = createAdjacentDict(lines, isDebug)

    while True:
        removeOuterNodes(adjacent_node_dict, isDebug)

        if len(adjacent_node_dict) == 1:
            if isDebug:
                print(f"Middle node: ${next(iter(adjacent_node_dict))}")

            break
            
    return int(next(iter(adjacent_node_dict)))



print("%%% Test 1 %%%")
value1 = calculate_cheksum("06_t1.txt", isDebug=False)

Expected = 6
print("Result: ", value1)
assert value1 == Expected, "Not expected result." 


print("%%% Part 1 %%%")
value1 = calculate_cheksum("06_p1.txt", isDebug=False)

Expected = 972
print("Result: ", value1)
assert value1 == Expected, "Not expected result." 




