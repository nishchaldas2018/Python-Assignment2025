original_list = [1, 2, 2, 3, 4, 4, 5, 1]
unique_list = []

for item in original_list:
    if item not in unique_list:
        unique_list.append(item)

print("Unique list:", unique_list)
