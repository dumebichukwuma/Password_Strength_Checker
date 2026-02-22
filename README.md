# Password Strength Checker

A Python GUI application that evaluates the strength of passwords using multiple criteria and provides a visual feedback via a progress bar. This tool helps users create stronger, more secure passwords.

---

## Features

- Checks password **length** and rewards longer passwords.
- Validates the use of **uppercase, lowercase, numbers, and special characters**.
- Detects **common passwords** to prevent weak choices.
- Identifies **patterns** and repeated characters that reduce security.
- Calculates **entropy** for additional strength measurement.
- Provides a **real-time progress bar** and descriptive messages for password strength:
  - Very Weak
  - Weak
  - Moderate
  - Strong
  - Very Strong

---

## Screenshots

<img width="1365" height="717" alt="image" src="https://github.com/user-attachments/assets/fb3dfc6f-888a-412f-bf8a-e8d9af06d8ed" />



## Installation

1. Clone the repository:

```bash
git clone https://github.com/<your-username>/PasswordStrengthChecker.git
cd PasswordStrengthChecker
```

2. Install dependencies:

```bash
pip install customtkinter
pip install data-password-entropy
```

## Usage

```bash
python password_checker.py
```

