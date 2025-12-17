text = "Elephant"

print(f"Original string: {text}")

try:
    text[0] = 'J'

except TypeError as e:
    print("\n--- Error Encountered ---")
    print(f"Error Message: {e}")
    print("Explanation: Strings in Python are immutable; you cannot modify individual characters.")

new_text = "J" + text[1:]
print(f"\nWorkaround (New String): {new_text}")
