from modules.hash import hashFile, verifyIntegrity
from modules.encryption import AES_EncryptionDecryption, RSA_EncryptionDecryption
from modules.password import checkStrength, hashPassword, verifyPassword
from getpass import getpass

def menu():
    print('\nSelect operation:')
    print('1. Hash file')
    print('2. Check file integrity')
    print('3. AES Encrypt/Decrypt')
    print('4. RSA Encrypt/Decrypt')
    print('5. Password Manager')
    print('0. Exit')

print('''
Initiating Cryptography Toolkit v1.0...
      
Welcome, Agent! Your mission, should you choose to accept it:
- Analyze and hash files to detect tampering
- Encrypt and decrypt messages with AES and RSA
- Securely manage passwords and access their strength

All systems online. Data protection protocols active.
Prepare to enter the world of digital secrecy!''')

while True:
    menu()
    choice = input('Enter choice (0-5): ')
    if choice == '0':
        break
    elif choice == '1':
        filePath = input('Enter file path: ')
        print(f'SHA Hash of File is: {hashFile(filePath)}')
    elif choice == '2':
        filePath1 = input('Enter file path 1: ')
        filePath2 = input('Enter file path 2: ')
        print(verifyIntegrity(filePath1, filePath2))
    elif choice == '3':
        message = input('Enter message: ')
        key, ciphertext, plaintext = AES_EncryptionDecryption(message)
        print(f'AES Key: {key}')
        print(f'AES Ciphertext: {ciphertext}')
        print(f'AES Plaintext: {plaintext}')
    elif choice == '4':
        message = input('Enter message: ')
        ciphertext, plaintext = RSA_EncryptionDecryption(message)
        print(f'RSA message, encrypted with a public key: {ciphertext}')
        print(f'RSA message, decrypted with a private key: {plaintext}')
    elif choice == '5':
        while True:
            password = getpass('Enter a password to check strength: ')
            print(checkStrength(password))
            if checkStrength(password).startswith('Weak'):
                print('Please choose a stronger password.')
            else: 
                break
        hashedPassword = hashPassword(password)
        print(f'Hashed password: {hashedPassword}')
        attempt = getpass('Re-enter the password to verify: ')
        print(verifyPassword(attempt, hashedPassword))
    else: 
        print('Invalid choice.')

print('''
Agent, you are exiting your cryptography toolkit. Stay sharp and secure out there!''')