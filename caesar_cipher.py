def caesar_cipher(text, shift, mode):
    result = ""

    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char

    return result


print("=== Caesar Cipher ===")
print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter your choice (1 or 2): ")

text = input("Enter the text: ")
shift = int(input("Enter the shift value: "))

if choice == "1":
    encrypted = caesar_cipher(text, shift, "encrypt")
    print("Encrypted text:", encrypted)
elif choice == "2":
    decrypted = caesar_cipher(text, shift, "decrypt")
    print("Decrypted text:", decrypted)
else:
    print("Invalid choice!")
