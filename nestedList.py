nested_list = [[1, 2, 3], [4, 5], [10, 20, 30]]
sums = []

for sublist in nested_list:
    sums.append(sum(sublist))

print("Sums of inner lists:", sums)
