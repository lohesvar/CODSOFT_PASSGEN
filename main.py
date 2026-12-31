"""CodSoft Task 3: Cryptographically secure password generator."""
import secrets
import string

def generate_password(length, use_upper=True, use_digits=True, use_symbols=True):
    if length < 1:
        raise ValueError("Password length must be at least 1.")

    groups = [string.ascii_lowercase]
    if use_upper:
        groups.append(string.ascii_uppercase)
    if use_digits:
        groups.append(string.digits)
    if use_symbols:
        groups.append("!@#$%^&*()-_=+[]{};:,.?")

    if length < len(groups):
        raise ValueError(
            f"Length must be at least {len(groups)} to include every selected character type."
        )

    # Guarantee at least one character from each selected group.
    password_chars = [secrets.choice(group) for group in groups]
    alphabet = "".join(groups)
    password_chars.extend(secrets.choice(alphabet) for _ in range(length - len(password_chars)))

    # Securely shuffle so the required character types are not in predictable positions.
    for index in range(len(password_chars) - 1, 0, -1):
        swap_index = secrets.randbelow(index + 1)
        password_chars[index], password_chars[swap_index] = (
            password_chars[swap_index], password_chars[index]
        )
    return "".join(password_chars)

def ask_yes_no(prompt, default=True):
    while True:
        answer = input(prompt).strip().lower()
        if not answer:
            return default
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Enter y or n.")

def main():
    print("========== PASSWORD GENERATOR ==========")
    while True:
        try:
            length = int(input("Desired password length (minimum 1): "))
            if length < 1:
                print("Length must be at least 1.")
                continue
            break
        except ValueError:
            print("Please enter a whole number.")

    upper = ask_yes_no("Include uppercase letters? (Y/n): ")
    digits = ask_yes_no("Include numbers? (Y/n): ")
    symbols = ask_yes_no("Include symbols? (Y/n): ")
    selected_types = 1 + upper + digits + symbols
    if length < selected_types:
        print(f"Your selected options need a length of at least {selected_types}.")
        return

    password = generate_password(length, upper, digits, symbols)
    print(f"\nGenerated password: {password}")
    print("Tip: Save it in a trusted password manager. Do not reuse passwords.")

if __name__ == "__main__":
    main()
