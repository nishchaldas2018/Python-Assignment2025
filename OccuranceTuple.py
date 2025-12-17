my_tuple = (1, 2, 3, 2, 4, 2, 5)
target = 2
count = 0

for item in my_tuple:
    if item == target:
        count += 1

print(f"The element {target} appears {count} times.")
