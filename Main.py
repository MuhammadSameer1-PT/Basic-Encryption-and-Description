def encrypt(text, shift):
    encrypted = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                encrypted += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                encrypted += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            encrypted += char

    return encrypted


def decrypt(text, shift):
    decrypted = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                decrypted += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            else:
                decrypted += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
        else:
            decrypted += char

    return decrypted


def main():
    print("=" * 50)
    print("   Basic Encryption & Decryption (Caesar Cipher)")
    print("=" * 50)

    message = input("Enter your message: ")

    while True:
        try:
            shift = int(input("Enter shift key (1-25): "))
            if 1 <= shift <= 25:
                break
            else:
                print("Shift key must be between 1 and 25.")
        except ValueError:
            print("Please enter a valid number.")

    encrypted_text = encrypt(message, shift)
    decrypted_text = decrypt(encrypted_text, shift)

    print("\n----- Result -----")
    print("Original Message :", message)
    print("Encrypted Text   :", encrypted_text)
    print("Decrypted Text   :", decrypted_text)


if __name__ == "__main__":
    main()