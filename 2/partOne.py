# Extracting program from input.txt
with open('input.txt', 'r') as input_file:
    input_data = input_file.read() # input_data is a single string that covers the entire input file (probably includes \n)


# Distance Traveling Matrix
# Rows = Starting Waypoint R O Y G B V
# Columns = Ending Waypoint R O Y G B V
# e.g., starting at r and going to r, (r, r) --> (0, 0) = 6
#       starting at o and going to b, (o, b) --> (1, 4) = 3
distance_matrix = [
#    R  O  Y  G  B  V
    [6, 1, 2, 3, 4, 5], # R
    [5, 6, 1, 2, 3, 4], # O
    [4, 5, 6, 1, 2, 3], # Y
    [3, 4, 5, 6, 1, 2], # G
    [2, 3, 4, 5, 6, 1], # B
    [1, 2, 3, 4, 5, 6]  # V
]

# Row/Column Representation
letter_to_index = {
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5,
}


# Iterating over each waypoint from input program
distance_count = 0      # Variable for accumulating distance
starting_waypoint = 'r' # All robots start at r at the beginning

# For each character, set it as the ending waypoint, find the distance from starting waypoint to ending from matrix, add to accumulator, then set ending waypoint as the starting for the next iteration
for waypoint in input_data:
    ending_waypoint = waypoint

    starting_index = letter_to_index[starting_waypoint]
    ending_index = letter_to_index[ending_waypoint]

    distance_count += distance_matrix[starting_index][ending_index]

    starting_waypoint = ending_waypoint

print(distance_count)