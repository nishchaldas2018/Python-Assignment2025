nums = [10, 20, 4, 45, 99, 99, 45]

unique_nums = list(set(nums))
unique_nums.sort()

if len(unique_nums) < 2:
    print("List is too short.")
else:
    print("Second largest element:", unique_nums[-2])
