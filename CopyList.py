import copy

original = [[1, 2, 3], [4, 5, 6]]

shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0][0] = "CHANGED"

print("Original:", original)
print("Shallow Copy (affected):", shallow)
print("Deep Copy (not affected):", deep)
