def caesar_cipher(text, shift, mode):
    result = ""

    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            if char.isupper():
                result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            result += char

    return result


message = input("Enter the message: ")
shift = int(input("Enter the shift value: "))

choice = input("Type 'encrypt' or 'decrypt': ").lower()

if choice == "encrypt":
    print("Encrypted Message:", caesar_cipher(message, shift, "encrypt"))

elif choice == "decrypt":
    print("Decrypted Message:", caesar_cipher(message, shift, "decrypt"))

else:
    print("Invalid choice!")