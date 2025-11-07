# 🔐 Cryptography Toolkit v1.0

## 🧠 Overview

**Cryptography Toolkit v1.0** is an interactive command-line application built in Python that demonstrates key concepts of **modern cryptography** — including **hashing, file integrity verification, encryption**, and **password protection**.

## ⚙️ Features

### 🪶 1. File Hashing & Integrity Verification
- Generate **SHA-256** hash of any file.
- Verify if two files are identical or if one has been tampered with.

### 🔒 2. Symmetric Encryption (AES-GCM)
- Encrypt and decrypt text using **AES-GCM** (Advanced Encryption Standard in Galois/Counter Mode).
- Uses a **random 256-bit key** and **unique nonce** for every encryption session.

### 🔐 3. Asymmetric Encryption (RSA)
- Encrypt messages using **RSA public key**.
- Decrypt messages using **RSA private key**.
- Implements **OAEP (Optimal Asymmetric Encryption Padding)** for strong cryptographic protection.

### 🔑 4. Password Strength & Security
- Test password strength using the **zxcvbn** library.
- Hash passwords using **bcrypt**.
- Verify passwords securely with salt-based hashing.

## 🚀 Steps to Run
1. **Clone the repository**
    ```bash
    git clone https://github.com/raghuvansh-sahil/cryptography-toolkit
    cd cryptography-toolkit
    ```
2. **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```
3. **Run the toolkit**
    ```bash
    python main.py
    ```