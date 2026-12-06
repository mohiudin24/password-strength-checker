# Password Strength Checker

A beginner cybersecurity project in Python. It checks how strong a password is and explains how to make it stronger.

**Built by:** Ghulam Mohiuddin, BSc (Hons) Computer Science (Cybersecurity) with specialism in Digital Forensics, Asia Pacific University

**Level:** First-year beginner. Uses only variables, `if/else`, loops, functions and strings, the same Python you learn in Weeks 3 to 5.

## What it does

- Scores a password from 0 to 100
- Checks length, upper-case, lower-case, numbers and symbols
- Warns you if your password is on a common-passwords list
- Warns you about repeated characters like `aaa` and about using only letters or only numbers
- Gives simple feedback on how to improve it

Your password is never saved, printed in full, or sent anywhere.

## How to run it

No extra libraries needed. Python 3 is the only requirement.

```bash
# Safest way, your typing is hidden
python3 password_checker.py

# Or pass a test password directly
python3 password_checker.py --password MyTestPass123!
```

Do not test it with a real password from one of your accounts. Use a made-up test password.

## Example output

```
Password Strength Result
Score:    85/100
Strength: Strong
Length:   16 characters
How to improve it:
  - Great length (16 or more characters).
```

A weak password looks like this:

```
Score:    0/100
Strength: Very Weak
Length:   8 characters
How to improve it:
  - Too short. Use at least 8 characters, ideally 12 or more.
  - Add an upper-case letter (A-Z).
  - Add a symbol, for example ! @ # $ %.
  - This is a very common password. Do not use it.
```

## How it works

1. **Length:** 16 or more characters scores highest. Length matters more than anything else.
2. **Variety:** It checks for four types of characters. Mixing them makes guessing much harder.
3. **Common passwords:** It loads `common_passwords.txt` and checks if your password is in it. If it is, the score drops to 0.
4. **Bad patterns:** It uses a simple pattern check to spot the same character repeated 3 times.

## Files

- `password_checker.py` - the checker, all the code is in this one file
- `common_passwords.txt` - a small sample list of common passwords, for learning only
- `README.md` - this file
- `requirements.txt` - no extra libraries needed, Python standard library only

## What I learned building this

- Strings, loops and functions in Python
- Why length and variety matter for passwords
- Why common passwords are unsafe, even if they look complex
- How to give a user clear, helpful feedback instead of just a number

## For LinkedIn

**Project title:** Password Strength Checker

**Description to paste on LinkedIn:**
Built a password strength checker in Python. It scores a password from 0 to 100 based on length, character variety and common-password checks, and explains how to improve it. Built with only Python basics, no external libraries. The password is never saved or sent anywhere.

**Skills:** Python, Cybersecurity, Authentication, Password Security
