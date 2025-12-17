s1 = {1, 2, 3, 4, 5}
s2 = {4, 5, 6, 7, 8}

s1.difference_update(s2)

print("Set 1 after removing common elements:", s1) # {1, 2, 3}
