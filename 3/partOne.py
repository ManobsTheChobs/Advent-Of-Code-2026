# Initial thoughts, go through each line, and enter each tree as a point or index (x, y), then for each line of trees, find the next one on the same line,
# If there is none, there is no square possible skip, if there is, calculate the distance to it, then try to find a tree on same y-axis sam distance below,
# If there is non, there is no square possible skip, if there is, check if there is a tree on the same x-axis the same distance away etc. and keep going
# Do this iterating over each line, this should produce an answer since proceeding squares cannot be counted if they are forced to include points from
# The starting line, and if they are, then they must be a part of current line calcuations and proceeding iterations won't calculate the same squares since
# They'll be starting at the next line where the previous squares' indeces don't exist.