## 🔐 Password Strength Checker + Suggestions

A simple Python GUI application built with Tkinter that checks password strength, generates strong password suggestions, and provides basic password encoding/decoding functionality.

## ✨ Features
✅ Password Strength Checker
🔒 Password Encoding (Base64)
🔓 Password Decoding
📋 Copy to Clipboard Option
💡 Strong Password Suggestions
🎨 Simple and User-Friendly GUI

## 🛠️ Technologies Used
1. Python 3
2. Tkinter
3. Base64
4. Regex (re)
5. Random & String Modules

## 📌 Password Strength Criteria
The application checks:
1. Minimum 8 characters
2. Uppercase letters
3. Lowercase letters
4. Numbers
5. Special characters

## Strength Levels
🟢 Strong
🟡 Medium
🔴 Weak

🚀 How to Run
1. Install Python 3 on your system.
2. Save the code as password_checker.py
3. Open terminal or command prompt.
4. Then type  :

```bash
python password_checker.py
```

## 📷 Application Functions
🔐 Check Password Strength
Enter a password and click "Check Strength" to analyze security level.

💡 Generate Suggestions
The app automatically generates 3 strong password suggestions.

🔒 Encrypt Password
Passwords are encoded using Base64 encoding.

🔓 Decode Password
Encoded text can be decoded back to the original password.

📋 Copy Buttons
Quickly copy encrypted or decoded text to clipboard.

## ⚠️ Note

This project uses Base64 encoding, which is not secure encryption for real-world password storage.
It is intended for educational purposes only.

For secure password storage, use:

Hashing algorithms like bcrypt
SHA-256
Argon2

## 📁 Project Structure

```plaintext
password-strength-checker/
│── password_checker.py
│── README.md
```
