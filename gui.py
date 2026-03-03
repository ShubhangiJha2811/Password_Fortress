import tkinter as tk
from tkinter import messagebox
from tkinter.ttk import Progressbar
from strength_checker import check_password_strength

# ------------------ Eye Toggle Logic ------------------
password_visible = False

def toggle_eye():
    global password_visible
    if password_visible:
        password_entry.config(show="*")
        eye_btn.config(text="👁")
    else:
        password_entry.config(show="")
        eye_btn.config(text="🙈")
    password_visible = not password_visible


# ------------------ Analyze Password ------------------
def analyze_password():
    password = password_entry.get()

    if not password:
        messagebox.showwarning("Input Error", "Please enter a password")
        return

    score, strength, feedback, entropy, crack_time, salt, hashed = check_password_strength(password)

    strength_label.config(text=f"Strength: {strength}")
    score_label.config(text=f"Score: {score}/5")
    entropy_label.config(text=f"Entropy: {entropy} bits")
    crack_label.config(text=f"Estimated Crack Time: {crack_time}")

    progress_bar["value"] = (score / 5) * 100

    # Color coding
    colors = {
        "Very Weak": "red",
        "Weak": "orange",
        "Medium": "blue",
        "Strong": "green",
        "Very Strong": "dark green"
    }
    strength_label.config(fg=colors[strength])

    # Display salt
    salt_box.delete("1.0", tk.END)
    salt_box.insert(tk.END, salt)

    # Display hash
    hash_box.delete("1.0", tk.END)
    hash_box.insert(tk.END, hashed)

    # Feedback
    feedback_box.delete("1.0", tk.END)
    if feedback:
        for tip in feedback:
            feedback_box.insert(tk.END, f"- {tip}\n")
    else:
        feedback_box.insert(tk.END, "✔ Strong password! No improvements needed.")


# ------------------ GUI Setup ------------------
root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("500x620")
root.resizable(False, False)

# Title
tk.Label(
    root,
    text="Password Strength Analyzer",
    font=("Arial", 16, "bold")
).pack(pady=10)

# Password Label
tk.Label(root, text="Enter Password:").pack()

# Password Entry + Eye Button
entry_frame = tk.Frame(root)
entry_frame.pack(pady=5)

password_entry = tk.Entry(entry_frame, show="*", width=28, font=("Arial", 11))
password_entry.pack(side="left")

eye_btn = tk.Button(
    entry_frame,
    text="👁",
    command=toggle_eye,
    relief="flat",
    font=("Arial", 10)
)
eye_btn.pack(side="right", padx=5)

# Check Button
tk.Button(
    root,
    text="Check Strength",
    command=analyze_password,
    bg="#4CAF50",
    fg="white",
    width=20
).pack(pady=10)

# Results
strength_label = tk.Label(root, text="Strength:", font=("Arial", 12))
strength_label.pack()

score_label = tk.Label(root, text="Score:")
score_label.pack()

entropy_label = tk.Label(root, text="Entropy:")
entropy_label.pack()

crack_label = tk.Label(root, text="Estimated Crack Time:")
crack_label.pack(pady=5)

# Progress Bar
progress_bar = Progressbar(root, length=320, mode="determinate")
progress_bar.pack(pady=10)

# Salt
tk.Label(root, text="Salt (Stored Securely):").pack()
salt_box = tk.Text(root, height=1, width=62)
salt_box.pack(pady=5)

# Hash
tk.Label(root, text="Salted SHA-256 Hash:").pack()
hash_box = tk.Text(root, height=2, width=62)
hash_box.pack(pady=5)

# Suggestions
tk.Label(root, text="Suggestions:").pack()
feedback_box = tk.Text(root, height=5, width=60)
feedback_box.pack(pady=5)

# Run App
root.mainloop()
