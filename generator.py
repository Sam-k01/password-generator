#!/usr/bin/env python3
"""Simple command line password generator.

Passwords are built with the secrets module, so every character is chosen
from a cryptographically strong source of randomness.
"""

import argparse
import secrets
import string

SYMBOLS = "!@#$%^&*()-_=+[]{}:;,.<>?/"


def build_alphabet(digits=True, uppercase=True, symbols=False):
    """Return the characters a password may be built from."""
    alphabet = string.ascii_lowercase
    if uppercase:
        alphabet += string.ascii_uppercase
    if digits:
        alphabet += string.digits
    if symbols:
        alphabet += SYMBOLS
    return alphabet


def generate_password(length, alphabet):
    """Return one random password of the requested length."""
    if length < 1:
        raise ValueError("password length must be at least 1")
    if not alphabet:
        raise ValueError("the alphabet cannot be empty")
    return "".join(secrets.choice(alphabet) for _ in range(length))


def main():
    parser = argparse.ArgumentParser(
        description="Generate random passwords from the command line."
    )
    parser.add_argument(
        "-l", "--length", type=int, default=16,
        help="password length (default: 16)",
    )
    parser.add_argument(
        "-n", "--count", type=int, default=1,
        help="how many passwords to print (default: 1)",
    )
    parser.add_argument(
        "-s", "--symbols", action="store_true",
        help="include symbols in the password",
    )
    parser.add_argument(
        "--no-digits", action="store_true", help="exclude digits"
    )
    parser.add_argument(
        "--no-uppercase", action="store_true", help="exclude uppercase letters"
    )
    args = parser.parse_args()

    alphabet = build_alphabet(
        digits=not args.no_digits,
        uppercase=not args.no_uppercase,
        symbols=args.symbols,
    )

    for _ in range(args.count):
        print(generate_password(args.length, alphabet))


if __name__ == "__main__":
    main()
