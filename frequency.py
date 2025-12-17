# Pre-defined string
text = "programming"

frequency = {}

for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1


print(f"String: {text}")
print("Character frequencies:", frequency)
