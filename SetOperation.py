set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

print("Union:", set1 | set2)                      # {1, 2, 3, 4, 5, 6, 7, 8}
print("Intersection:", set1 & set2)               # {4, 5}
print("Difference (set1-set2):", set1 - set2)     # {1, 2, 3}
print("Symmetric Difference:", set1 ^ set2)       # {1, 2, 3, 6, 7, 8}
