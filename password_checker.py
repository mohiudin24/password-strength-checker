#!/usr/bin/env python3
"""
Password Strength Checker - Beginner Cybersecurity Project
Built by Ghulam Mohiuddin | BSc Cybersecurity (Digital Forensics), APU
First-year level: uses only variables, if/else, loops, functions and strings.

WHAT IT DOES:
    Checks how strong a password is and explains how to make it stronger.
    It never saves or sends your password anywhere.

HOW IT WORKS:
    It gives points for good habits and takes points away for weak ones:
      + length (longer is stronger)
      + using upper-case, lower-case, numbers and symbols
      - using a common password like "password123"
      - using the same character 3 times in a row, like "aaa"
      - using only letters or only numbers

HOW TO RUN IT:
    python3 password_checker.py
    python3 password_checker.py --password MyStrongPass123!

    The first way is safer, because it hides what you type.
    Do not use a real password you use for an account when testing.
    Use a made-up test password instead.
"""

import argparse
import getpass
import re
import string
from pathlib import Path


def load_common_passwords():
    """Load the small list of common passwords from common_passwords.txt."""
    common_file = Path(__file__).parent / "common_passwords.txt"
    common = set()
    if common_file.exists():
        for line in common_file.read_text(encoding="utf-8").splitlines():
            line = line.strip().lower()
            if line:
                common.add(line)
    return common


def check_password(password, common_passwords):
    """
    Check a password and return a score from 0 to 100,
    plus a list of feedback messages.
    """
    score = 0
    feedback = []

    length = len(password)

    # 1. Length - the most important factor
    if length >= 16:
        score += 30
        feedback.append("Great length (16 or more characters).")
    elif length >= 12:
        score += 25
        feedback.append("Good length (12 to 15 characters).")
    elif length >= 8:
        score += 15
        feedback.append("Okay length, but try 12 or more characters.")
    else:
        score += 0
        feedback.append("Too short. Use at least 8 characters, ideally 12 or more.")

    # 2. Character types - variety makes guessing much harder
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    types_used = sum([has_lower, has_upper, has_digit, has_symbol])

    if has_lower:
        score += 10
    else:
        feedback.append("Add a lower-case letter (a-z).")

    if has_upper:
        score += 10
    else:
        feedback.append("Add an upper-case letter (A-Z).")

    if has_digit:
        score += 10
    else:
        feedback.append("Add a number (0-9).")

    if has_symbol:
        score += 10
    else:
        feedback.append("Add a symbol, for example ! @ # $ %.")

    if types_used == 1:
        feedback.append("You only used one type of character. Mix letters, numbers and symbols.")

    # 3. Common password check - the easiest passwords for attackers to guess
    if password.lower() in common_passwords:
        score = 0
        feedback.append("This is a very common password. Do not use it.")
    elif password.lower() in ("qwerty", "123456", "letmein", "admin"):
        score = 0
        feedback.append("This is a very common password. Do not use it.")

    # 4. Repeated characters, like "aaa" or "111"
    if re.search(r"(.)\1\1", password):
        score -= 10
        feedback.append("Avoid repeating the same character 3 times, like 'aaa'.")

    # 5. Only letters or only numbers
    if password.isalpha() or password.isdigit():
        score -= 10
        feedback.append("Do not use only letters or only numbers. Mix them.")

    # Keep the score between 0 and 100
    score = max(0, min(100, score))
    return score, feedback


def get_strength_label(score):
    """Turn a score into a simple label."""
    if score >= 80:
        return "Strong"
    if score >= 60:
        return "Good"
    if score >= 40:
        return "Weak"
    return "Very Weak"


def main():
    parser = argparse.ArgumentParser(description="Check how strong a password is. Your password is never saved or sent anywhere.")
    parser.add_argument("--password", help="Password to check (safer to leave this out and type it hidden instead)")
    args = parser.parse_args()

    if args.password:
        password = args.password
    else:
        print("Type a test password. It will be hidden as you type.")
        print("Do not use a real password from one of your accounts.")
        password = getpass.getpass("Password: ")

    if not password:
        print("No password entered.")
        return

    common_passwords = load_common_passwords()
    score, feedback = check_password(password, common_passwords)
    label = get_strength_label(score)

    print()
    print("=" * 45)
    print("Password Strength Result")
    print("=" * 45)
    print(f"Score:    {score}/100")
    print(f"Strength: {label}")
    print(f"Length:   {len(password)} characters")
    print("-" * 45)
    print("How to improve it:")
    for tip in feedback:
        print(f"  - {tip}")
    print()
    print("Tip: A strong password is long, mixed, and not a common word.")
    print("Example of a strong pattern: 3 random words + a number + a symbol.")


if __name__ == "__main__":
    main()
