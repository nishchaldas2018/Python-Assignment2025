def reverse_words_only():

    text = input("Enter a string: ")


    words = text.split(" ")


    reversed_text = " ".join(word[::-1] for word in words)


    print("Result:", reversed_text)


reverse_words_only()
