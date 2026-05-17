import tkinter as tk
import base64
import re
import random
import string

def check_password_strength(password):
    """Simple password strength check."""
    score = 0
    if len(password) >= 8: score += 1
    if re.search(r"[A-Z]", password): score += 1
    if re.search(r"[a-z]", password): score += 1
    if re.search(r"\d", password): score += 1
    if re.search(r"[@$!%*?&#^()_=+\-]", password): score += 1

    if score >= 5:
        return "🟢 Strong", "green"
    elif score >= 3:
        return "🟡 Medium", "gold"
    else:
        return "🔴 Weak", "red"


def encrypt_password(password):
    """Encode password (reversible, short)."""
    encoded = base64.urlsafe_b64encode(password.encode()).decode()
    return encoded[:12]  # shorten to under 12 chars


def decrypt_password(encoded_text):
    """Decode the short encoded password."""
    try:
        while len(encoded_text) % 4 != 0:
            encoded_text += "="
        decoded = base64.urlsafe_b64decode(encoded_text.encode()).decode()
        return decoded
    except Exception:
        return "❌ Invalid encoded text"


def copy_to_clipboard(text, message_label):
    """Copy given text to clipboard."""
    root.clipboard_clear()
    root.clipboard_append(text)
    root.update()
    message_label.config(text="✅ Copied!", fg="lightgreen")
    root.after(2000, lambda: message_label.config(text=""))


def suggest_passwords(base_word):
    """Generate 3 strong password suggestions based on user input."""
    base = re.sub(r'[^a-zA-Z0-9]', '', base_word)
    if not base:
        base = "User"

    specials = "@$#%&*!?"
    suggestions = []
    for _ in range(3):
        suggestion = (
            base.capitalize() +
            random.choice(specials) +
            str(random.randint(10, 999)) +
            random.choice(string.ascii_uppercase)
        )
        suggestions.append(suggestion)
    return suggestions


def on_check():
    password = entry_password.get()
    strength, color = check_password_strength(password)
    lbl_strength.config(text=f"Password Strength: {strength}", fg=color)

    encrypted = encrypt_password(password)
    lbl_encrypted_value.config(text=encrypted)
    btn_copy_encrypted.config(state="normal")
    lbl_copy_msg.config(text="")

    # Clear old suggestions
    for widget in frame_suggestions.winfo_children():
        widget.destroy()

    # Generate and display suggestions
    tk.Label(frame_suggestions, text="💡 Suggested Passwords:", bg="#333", fg="cyan", font=("Arial", 11, "bold")).pack(anchor="w")
    for sug in suggest_passwords(password):
        tk.Label(frame_suggestions, text=f"→ {sug}", bg="#333", fg="lightblue", font=("Courier", 10)).pack(anchor="w")


def on_decrypt():
    encoded = entry_decode.get()
    decoded = decrypt_password(encoded)
    lbl_decoded_value.config(text=decoded)
    if not decoded.startswith("❌"):
        btn_copy_decoded.config(state="normal")
    else:
        btn_copy_decoded.config(state="disabled")
    lbl_copy_msg.config(text="")


# ---------- GUI ----------
root = tk.Tk()
root.title("🔐 Simple Password Checker + Suggestions")
root.geometry("450x550")
root.config(bg="#333")

tk.Label(root, text="🔐 Password Strength Checker", bg="#333", fg="white", font=("Arial", 15, "bold")).pack(pady=10)

# Password Entry
entry_password = tk.Entry(root, width=35, show="*", font=("Arial", 12))
entry_password.pack(pady=5)

tk.Button(root, text="Check Strength", command=on_check, bg="#6c63ff", fg="white", relief="flat").pack(pady=5)

# Strength Label
lbl_strength = tk.Label(root, text="", bg="#333", fg="white", font=("Arial", 12))
lbl_strength.pack(pady=5)

# Encrypted Password
tk.Label(root, text="🔒 Encrypted:", bg="#333", fg="white", font=("Arial", 12)).pack()
lbl_encrypted_value = tk.Label(root, text="", bg="#333", fg="cyan", font=("Courier", 12))
lbl_encrypted_value.pack(pady=3)

btn_copy_encrypted = tk.Button(root, text="Copy Encrypted", state="disabled",
                               command=lambda: copy_to_clipboard(lbl_encrypted_value.cget("text"), lbl_copy_msg),
                               bg="#6c63ff", fg="white", relief="flat")
btn_copy_encrypted.pack(pady=3)

# Suggestions Frame
frame_suggestions = tk.Frame(root, bg="#333")
frame_suggestions.pack(pady=10, fill="x", padx=30)

# Decode Section
tk.Label(root, text="\nDecode Encrypted Text:", bg="#333", fg="white", font=("Arial", 12)).pack()
entry_decode = tk.Entry(root, width=35, font=("Arial", 12))
entry_decode.pack(pady=5)

tk.Button(root, text="Decode", command=on_decrypt, bg="#4caf50", fg="white", relief="flat").pack(pady=5)

lbl_decoded_value = tk.Label(root, text="", bg="#333", fg="lightgreen", font=("Courier", 12))
lbl_decoded_value.pack(pady=3)

btn_copy_decoded = tk.Button(root, text="Copy Decoded", state="disabled",
                             command=lambda: copy_to_clipboard(lbl_decoded_value.cget("text"), lbl_copy_msg),
                             bg="#4caf50", fg="white", relief="flat")
btn_copy_decoded.pack(pady=3)

# Copy Status Message
lbl_copy_msg = tk.Label(root, text="", bg="#333", fg="lightgreen", font=("Arial", 10))
lbl_copy_msg.pack(pady=5)

root.mainloop()
