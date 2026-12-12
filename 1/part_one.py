import math

with open('input.txt', 'r') as in_file:
    in_data = in_file.read() # in_data is a single string that covers the entire input file (probably includes \n)

id_str_list = in_data.split('\n') # List of each ID as string in the input file

# Initial empty dictionary holding one instance of each id
id_dict = {}

# Iterate over each id in the string list
for id_str in id_str_list:
    # If current id already in dictionary, just accumulate the value 
    if id_str in id_dict.keys():
        id_dict[id_str] = id_dict[id_str] + 1
    # Else, add the current id to the dictionary and set its value as one (first discovery of id)
    else:
        id_dict[id_str] = 1

# turn dictionary into list of tuples with .items(), then sort the list over the second item in each tuple which is the value on the dict
sorted_tuples = sorted(id_dict.items(), key=lambda item: item[1], reverse=True) # Sort in reverse to get highest number first

# Take out the top 3 most common ids
top_three = sorted_tuples[:3]

# Print the dictionary, keys are ids, values are the number of times they appear in the list
print(top_three)

# make new list with map() turning each element only to the IDs and casting to INT
three_ids = list(map(lambda t: int(t[0]), top_three))

# multiply them together to get the product which is the solution
product = math.prod(three_ids)

# Print the solution
print(product)