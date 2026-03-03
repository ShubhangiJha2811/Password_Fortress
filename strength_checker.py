import re
import math
import hashlib
import secrets  # secure random generator

def generate_salt():
    return secrets.token_hex(16)  # 32-character salt


def salted_hash_password(password, salt):
    combined = password + salt
    return hashlib.sha256(combined.encode()).hexdigest()


def calculate_entropy(password):
    charset = 0

    if re.search(r"[a-z]", password):
        charset += 26
    if re.search(r"[A-Z]", password):
        charset += 26
    if re.search(r"[0-9]", password):
        charset += 10
    if re.search(r"[!@#$%^&*()_+]", password):
        charset += 10

    if charset == 0:
        return 0, 0

    entropy = len(password) * math.log2(charset)
    combinations = charset ** len(password)

    return round(entropy, 2), combinations


def estimate_crack_time(combinations):
    guesses_per_second = 1_000_000_000
    seconds = combinations / guesses_per_second

    if seconds < 60:
        return f"{round(seconds,2)} seconds"
    elif seconds < 3600:
        return f"{round(seconds/60,2)} minutes"
    elif seconds < 86400:
        return f"{round(seconds/3600,2)} hours"
    elif seconds < 31536000:
        return f"{round(seconds/86400,2)} days"
    else:
        return f"{round(seconds/31536000,2)} years"


def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add numbers")

    if re.search(r"[!@#$%^&*()_+]", password):
        score += 1
    else:
        feedback.append("Add special characters")

    levels = ["Very Weak", "Weak", "Medium", "Strong", "Very Strong"]

    entropy, combinations = calculate_entropy(password)
    crack_time = estimate_crack_time(combinations)

    salt = generate_salt()
    salted_hash = salted_hash_password(password, salt)

    return (
        score,
        levels[score-1] if score > 0 else "Very Weak",
        feedback,
        entropy,
        crack_time,
        salt,
        salted_hash
    )
