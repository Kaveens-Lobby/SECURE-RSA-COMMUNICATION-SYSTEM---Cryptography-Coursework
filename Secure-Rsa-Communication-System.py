
#Course Work in Cryptography - 1
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
import base64
import os
from datetime import datetime

# ====================== BANNER ==================================
def display_banner():
    print("=" * 70)
    print(" " * 15 + "RSA CRYPTOGRAPHY SYSTEM")
    print(" " * 10 + "Commercial Bank of Ceylon PLC - Secure Communication")
    print("=" * 70)
    print(f"         Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(" " * 20 + "Developed in Sri Lanka by Kaveen Mithsaka")
    print("=" * 70)
    print()

# ====================== Key Management ==============================
def generate_keys():
    print("\n[+] Generating 2048-bit RSA Key Pair... (This may take a moment)")
    key = RSA.generate(2048)
    private_key = key.export_key()
    public_key = key.publickey().export_key()

    with open("private_key.pem", "wb") as f:
        f.write(private_key)
    with open("public_key.pem", "wb") as f:
        f.write(public_key)

    print("[+] Keys generated and saved successfully!")
    print("    → private_key.pem (KEEP THIS SECRET!)")
    print("    → public_key.pem  (Can be shared)")

def load_keys():
    try:
        private_key = RSA.import_key(open("private_key.pem", "rb").read())
        public_key = RSA.import_key(open("public_key.pem", "rb").read())
        print("[+] Keys loaded successfully!")
        return public_key, private_key
    except Exception as e:
        print(f"[-] Error loading keys: {e}")
        print("    Run 'Generate New Keys' first!")
        return None, None

# ======================== Encryption & Decryption ============================
def encrypt_message(public_key, message):
    cipher = PKCS1_OAEP.new(public_key)
    encrypted = cipher.encrypt(message.encode('utf-8'))
    return base64.b64encode(encrypted).decode('utf-8')

def decrypt_message(private_key, encrypted_b64):
    try:
        encrypted = base64.b64decode(encrypted_b64)
        cipher = PKCS1_OAEP.new(private_key)
        decrypted = cipher.decrypt(encrypted)
        return decrypted.decode('utf-8')
    except Exception as e:
        return f"[DECRYPTION FAILED] {str(e)}"

# ============================ Digital Signature ===================================
def sign_message(private_key, message):
    h = SHA256.new(message.encode('utf-8'))
    signature = pkcs1_15.new(private_key).sign(h)
    return base64.b64encode(signature).decode('utf-8')

def verify_signature(public_key, message, signature_b64):
    try:
        signature = base64.b64decode(signature_b64)
        h = SHA256.new(message.encode('utf-8'))
        pkcs1_15.new(public_key).verify(h, signature)
        return "✓ Signature VERIFIED - Message is authentic and untampered"
    except:
        return "✗ Signature INVALID - Message may have been tampered!"

# ======================== File Encryption =========================================
def encrypt_file(public_key, input_file, output_file):
    with open(input_file, 'rb') as f:
        data = f.read()
    encrypted = PKCS1_OAEP.new(public_key).encrypt(data)
    with open(output_file, 'wb') as f:
        f.write(base64.b64encode(encrypted))
    print(f"[+] File encrypted: {output_file}")

def decrypt_file(private_key, input_file, output_file):
    with open(input_file, 'rb') as f:
        encrypted_b64 = base64.b64decode(f.read())
    decrypted = PKCS1_OAEP.new(private_key).decrypt(encrypted_b64)
    with open(output_file, 'wb') as f:
        f.write(decrypted)
    print(f"[+] File decrypted: {output_file}")

# =============================== Main Menu ==================================
def main():
    display_banner()
    public_key = None
    private_key = None

    while True:
        print("\n" + "—" * 50)
        print("                  MAIN MENU")
        print("—" * 50)
        print("1. Generate New RSA Key Pair (2048-bit)")
        print("2. Load Existing Keys")
        print("3. Encrypt Message (Public Key)")
        print("4. Decrypt Message (Private Key)")
        print("5. Sign Message (Digital Signature)")
        print("6. Verify Signed Message")
        print("7. Encrypt File")
        print("8. Decrypt File")
        print("9. Exit")
        print("—" * 50)

        choice = input("\nSelect option (1-9): ").strip()

        if choice == '1':
            generate_keys()
            public_key, private_key = load_keys()

        elif choice == '2':
            public_key, private_key = load_keys()

        elif choice == '3':
            if not public_key:
                print("[-] Load or generate keys first!")
                continue
            msg = input("\nEnter message to encrypt: ")
            encrypted = encrypt_message(public_key, msg)
            print("\nENCRYPTED MESSAGE (Base64):")
            print(encrypted)

        elif choice == '4':
            if not private_key:
                print("[-] Private key required!")
                continue
            enc = input("\nPaste encrypted message: ")
            decrypted = decrypt_message(private_key, enc)
            print("\nDECRYPTED MESSAGE:")
            print(decrypted)

        elif choice == '5':
            if not private_key:
                print("[-] Private key required!")
                continue
            msg = input("\nEnter message to sign: ")
            sig = sign_message(private_key, msg)
            print("\nDIGITAL SIGNATURE:")
            print(sig)

        elif choice == '6':
            if not public_key:
                print("[-] Public key required!")
                continue
            msg = input("\nEnter original message: ")
            sig = input("Enter signature: ")
            result = verify_signature(public_key, msg, sig)
            print(f"\nRESULT: {result}")

        elif choice == '7':
            if not public_key:
                print("[-] Load keys first!")
                continue
            infile = input("Input file path: ")
            outfile = input("Output encrypted file (e.g., secret.enc): ")
            if os.path.exists(infile):
                encrypt_file(public_key, infile, outfile)
            else:
                print("[-] File not found!")

        elif choice == '8':
            if not private_key:
                print("[-] Private key required!")
                continue
            infile = input("Encrypted file path: ")
            outfile = input("Decrypted output file: ")
            if os.path.exists(infile):
                decrypt_file(private_key, infile, outfile)
            else:
                print("[-] File not found!")

        elif choice == '9':
            print("\nThank you for using Secure RSA System")
            break
        else:
            print("[-] Invalid option! Try again.")
#=====================The End===================================================
if __name__ == "__main__":
    main()
