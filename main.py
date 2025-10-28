from tkinter import *
from tkinter import ttk
import ciphers

root = Tk()
root.title("Ciphers")

mainframe = ttk.Frame(root, padding=(3, 3, 12, 12))
mainframe.grid(column=0, row=0, sticky=(N, W, E, S))

encrypt_text = StringVar()
decrypt_text = StringVar()
shift_key_text = StringVar()

encrypt = ttk.Entry(mainframe, width=7, textvariable=encrypt_text)
encrypt.grid(column=2, row=2, sticky=(W))
encrypt.config(width=30, font=(None, 12))

decrypt = ttk.Entry(mainframe, width=7, textvariable=decrypt_text)
decrypt.grid(column=4, row=2, sticky=(E))
decrypt.config(width=30, font=(None, 12))

shift_key_entry = ttk.Entry(mainframe, width=7, textvariable=shift_key_text)
shift_key_entry.grid(column=3, row=2, sticky=(W))
shift_key_entry.config(width=10, font=(None, 12))

label_encrypt = ttk.Label(mainframe, text="Decrypted Text", font=(None, 14))
label_encrypt.grid(column=2, row=1, sticky=(W))

label_shift = ttk.Label(mainframe, text="Shift Key", font=(None, 10))
label_shift.grid(column=3, row=1, sticky=(W))

label_decrypt = ttk.Label(mainframe, text="Encrypted Text", font=(None, 14))
label_decrypt.grid(column=4, row=1, sticky=(E))

cipher_options = list(["Caesar", "Atbash", "Vigenere", "Affine"])
selected_cipher = StringVar()
dropdown = ttk.Combobox(mainframe, textvariable=selected_cipher, values=cipher_options)
dropdown.grid(column=3, row=0, sticky=(W))

button_encrypt = ttk.Button(mainframe, text="Encrypt", command=lambda: apply_encryption(selected_cipher.get()))
button_encrypt.grid(column=2, row=3, sticky=(W, E))

button_decrypt = ttk.Button(mainframe, text="Decrypt", command=lambda: apply_decryption(selected_cipher.get()))
button_decrypt.grid(column=4, row=3, sticky=(W, E))

def apply_encryption(cipher_name):
    if cipher_name == "Caesar":
        try:
            shift = int(shift_key_text.get())
            encrypted = ciphers.encrpyt_caesar(encrypt_text.get(), shift)
            decrypt_text.set(encrypted)
        except ValueError:
            decrypt_text.set("Invalid Shift")
    elif cipher_name == "Atbash":
        encrypted = ciphers.encrypt_atbash(encrypt_text.get())
        decrypt_text.set(encrypted)
    elif cipher_name == "Vigenere":
        try:
            key = shift_key_text.get()
            encrypted = ciphers.encrypt_vigenere(encrypt_text.get(), key)
            decrypt_text.set(encrypted)
        except ValueError:
            decrypt_text.set("Invalid Shift")
    elif cipher_name == "Affine":
        try:
            a, b = map(int, shift_key_text.get().split(','))
            encrypted = ciphers.encrypt_affine(encrypt_text.get(), a, b)
            decrypt_text.set(encrypted)
        except ValueError:
            decrypt_text.set("Invalid Key")


def apply_decryption(cipher_name):
    if cipher_name == "Caesar":
        try:
            shift = int(shift_key_text.get())
            decrypted = ciphers.decrypt_caesar(decrypt_text.get(), shift)
            encrypt_text.set(decrypted)
        except ValueError:
            encrypt_text.set("Invalid Shift")
    elif cipher_name == "Atbash":
        decrypted = ciphers.decrypt_atbash(decrypt_text.get())
        encrypt_text.set(decrypted)
    elif cipher_name == "Vigenere":
        try:
            key = shift_key_text.get()
            decrypted = ciphers.decrypt_vigenere(decrypt_text.get(), key)
            encrypt_text.set(decrypted)
        except ValueError:
            encrypt_text.set("Invalid Shift")
    elif cipher_name == "Affine":
        try:
            a, b = map(int, shift_key_text.get().split(','))
            decrypted = ciphers.decrypt_affine(decrypt_text.get(), a, b)
            encrypt_text.set(decrypted)
        except ValueError:
            encrypt_text.set("Invalid Key")

root.mainloop()
