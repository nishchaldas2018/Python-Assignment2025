
string = input("Enter a string: ")

formatted_string = string.lower().replace(" ", "")

reversed_string = formatted_string[::-1]

if formatted_string == reversed_string:
    print(f"'{string}' is a palindrome.")
else:
    print(f"'{string}' is not a palindrome.")
