def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():  # Encrypt only letters
            shift_base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char  # Keep non-letters unchanged
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)  # Decryption is just reversing the shift

# User input
message = input("Enter your message: ")
shift = int(input("Enter shift value (number): "))
choice = input("Do you want to (E)ncrypt or (D)ecrypt? ").upper()

if choice == 'E':
    encrypted = caesar_encrypt(message, shift)
    print(f"Encrypted message: {encrypted}")
elif choice == 'D':
    decrypted = caesar_decrypt(message, shift)
    print(f"Decrypted message: {decrypted}")
else:
    print("Invalid choice! Please choose 'E' or 'D'.")
