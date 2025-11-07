import argparse
import secrets
import string

try:
    import pyperclip
    PYPERCLIP_AVAILABLE = True
except Exception:
    PYPERCLIP_AVAILABLE = False


def generate_password(length=16, use_upper=True, use_digits=True, use_symbols=True, avoid_ambiguous=False):
    pool = string.ascii_lowercase
    if use_upper:
        pool += string.ascii_uppercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += "!@#$%^&*()-_=+[]{};:,.<>?"
    if avoid_ambiguous:
        for ch in 'Il1O0':
            pool = pool.replace(ch, '')
    if not pool:
        raise ValueError('Character pool is empty')
    return ''.join(secrets.choice(pool) for _ in range(length))


def main():
    parser = argparse.ArgumentParser(description='Generate a strong random password')
    parser.add_argument('-l', '--length', type=int, default=16, help='Password length (default 16)')
    parser.add_argument('--no-upper', dest='upper', action='store_false', help='Exclude uppercase characters')
    parser.add_argument('--no-digits', dest='digits', action='store_false', help='Exclude digits')
    parser.add_argument('--no-symbols', dest='symbols', action='store_false', help='Exclude symbols')
    parser.add_argument('--no-ambiguous', dest='avoid_ambiguous', action='store_true', help='Avoid ambiguous chars like I, l, 1, O, 0')
    parser.add_argument('--copy', action='store_true', help='Copy password to clipboard (requires pyperclip)')

    args = parser.parse_args()
    pwd = generate_password(length=args.length, use_upper=args.upper, use_digits=args.digits, use_symbols=args.symbols, avoid_ambiguous=args.avoid_ambiguous)
    print(pwd)
    if args.copy:
        if PYPERCLIP_AVAILABLE:
            pyperclip.copy(pwd)
            print('(Copied to clipboard)')
        else:
            print('(pyperclip not installed; cannot copy)')


if __name__ == '__main__':
    main()
