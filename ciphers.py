# implementation of a bunch of ciphers put here for convenience and then imported into main.
#caesars cipher
def encrpyt_caesar(text, shift):
    encrpted_text = ""
    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            encrpted_text += chr((ord(char) - base + shift) % 26 + base)
        else:
            encrpted_text += char
    return encrpted_text

def decrypt_caesar(text, shift):
    return encrpyt_caesar(text, -shift)
#atbash cipher
def encrypt_atbash(text):
    encrypted_text = ""
    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            encrypted_text += chr(base + (25 - (ord(char) - base)))
        else:
            encrypted_text += char
    return encrypted_text

def decrypt_atbash(text):
    return encrypt_atbash(text)

def encrypt_vigenere(text, key):
    encrypted_text = ""
    key_length = len(key)
    key_index = 0

    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            shift = ord(key[key_index % key_length].lower()) - 97
            encrypted_text += chr((ord(char) - base + shift) % 26 + base)
            key_index += 1
        else:
            encrypted_text += char
    return encrypted_text

def decrypt_vigenere(text, key):
    decrypted_text = ""
    key_length = len(key)
    key_index = 0

    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            shift = ord(key[key_index % key_length].lower()) - 97
            decrypted_text += chr((ord(char) - base - shift) % 26 + base)
            key_index += 1
        else:
            decrypted_text += char
    return decrypted_text


def encrypt_affine(text, a, b):
    encrypted_text = ""
    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            encrypted_text += chr((a * (ord(char) - base) + b) % 26 + base)
        else:
            encrypted_text += char
    return encrypted_text

def decrypt_affine(text, a, b):
    decrypted_text = ""
    a_inv = pow(a, -1, 26)  # Modular multiplicative inverse of a under mod 26
    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            decrypted_text += chr((a_inv * ((ord(char) - base) - b)) % 26 + base)
        else:
            decrypted_text += char
    return decrypted_text
