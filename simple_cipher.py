def prject_20_caesar_cipher():
    """Encrypt and decrypt message using Caesar cipher"""

    def encrypt(text, shift):
        result = ""
        for char in text:
            if char.isalpha():
                ascii_offset = 65 if char.isupper() else 97
                shifted = (ord(char) - ascii_offset + shift) % 26
                result += chr(shifted + ascii_offset)
            else:
                result += char
        return result
    
    def decrypt(text, shift):
        return encrypt(text, -shift)
    
    print("=== Caesar Cipher ===")
    print("1. Encrypt message")
    print("2. Decrypt message")

    choice = input("Choose an option: ")
    message = input("Enter your message: ")
    shift = int(input("Enter shift value (1-25): "))

    if choice == "1":
        encrypted = encrypt(message, shift)
        print(f"Encrypted: {encrypted}")
    elif choice == "2":
        decrypted = decrypt(message, shift)
        print(f"Decryted: {decrypted}")
prject_20_caesar_cipher()