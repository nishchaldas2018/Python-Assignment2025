def count_all_types():

    text = input("Enter a string: ")


    vowels = consonants = digits = special = 0
    vowel_list = "aeiouAEIOU"


    for char in text:
        if char.isalpha():
            if char in vowel_list:
                vowels += 1
            else:
                consonants += 1
        elif char.isdigit():
            digits += 1
        else:
            special += 1


    print(f"Vowels: {vowels}")
    print(f"Consonants: {consonants}")
    print(f"Digits: {digits}")
    print(f"Special Characters: {special}")



count_all_types()
