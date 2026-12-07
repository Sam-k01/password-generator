# password-generator

Simple Python command line password generator. No third-party packages: it uses the standard library secrets module, so every character is taken from a cryptographically strong random source.

## Requirements

Python 3.8 or newer. Nothing to install.

## Usage

    python3 generator.py
    python3 generator.py --length 24 --symbols
    python3 generator.py -l 32 -n 5 -s
    python3 generator.py --help

## Options

- -l, --length INT &nbsp;password length (default: 16)
- -n, --count INT &nbsp;how many passwords to print (default: 1)
- -s, --symbols &nbsp;include symbols in the password
- --no-digits &nbsp;exclude digits
- --no-uppercase &nbsp;exclude uppercase letters

Lowercase letters, uppercase letters and digits are used by default. Passwords are printed to standard output, one per line.
