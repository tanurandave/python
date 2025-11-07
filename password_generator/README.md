# Password Generator

Simple CLI password generator using Python's `secrets` and `string` modules.

Usage:

```powershell
python .\password_generator.py -l 20 --no-ambiguous --copy
```

Options:
- -l / --length: password length (default 16)
- --no-upper: exclude uppercase letters
- --no-digits: exclude digits
- --no-symbols: exclude symbols
- --no-ambiguous: avoid ambiguous characters (I, l, 1, O, 0)
- --copy: copy to clipboard (requires `pyperclip`)
