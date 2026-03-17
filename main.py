import secrets
import string
import argparse
import sys
import math
import pyperclip  # To copy password to clipboard automatically

def calculate_entropy(password, pool_size):
    """Calculates bits of entropy: L * log2(R)"""
    if not password:
        return 0
    return len(password) * math.log2(pool_size)

def get_strength_label(bits):
    """Categorizes password strength based on entropy bits."""
    if bits < 40: return "🔴 Very Weak"
    if bits < 60: return "🟠 Weak"
    if bits < 80: return "🟡 Good"
    return "🟢 Excellent (Secure)"

def generate_password(length, use_digits=True, use_special=True):
    """Generates a password and returns it along with the pool size used."""
    chars = string.ascii_letters
    pool_size = 52 # a-z, A-Z
    
    if use_digits:
        chars += string.digits
        pool_size += 10
    if use_special:
        chars += string.punctuation
        pool_size += 32
    
    # Securely select random characters
    password = ''.join(secrets.choice(chars) for _ in range(length))
    return password, pool_size

def main():
    parser = argparse.ArgumentParser(description="Secure Password Generator with Strength Meter")
    parser.add_argument("-l", "--length", type=int, help="Length of the password")
    parser.add_argument("-d", "--digits", action="store_true", help="Include numbers")
    parser.add_argument("-s", "--special", action="store_true", help="Include special characters")

    args = parser.parse_args()

    # Determine if we should use CLI arguments or Interactive Mode
    if len(sys.argv) > 1:
        length = args.length if args.length else 12
        use_digits = args.digits
        use_special = args.special
    else:
        print("--- 🛡️ Secure Password Generator ---")
        try:
            length_input = input("Enter desired length (default 12): ").strip()
            length = int(length_input) if length_input else 12
            
            use_digits = input("Include digits? (y/n, default y): ").lower() != 'n'
            use_special = input("Include special characters? (y/n, default y): ").lower() != 'n'
        except ValueError:
            print("⚠️ Invalid input detected. Falling back to default settings.")
            length, use_digits, use_special = 12, True, True

    # Generate the password
    password, pool_size = generate_password(length, use_digits, use_special)
    entropy = calculate_entropy(password, pool_size)
    
    # Display Results
    print("\n" + "="*45)
    print(f"Your Password:  {password}")
    print("-" * 45)
    print(f"Entropy Score:  {entropy:.2f} bits")
    print(f"Strength:       {get_strength_label(entropy)}")
    
    # Clipboard functionality
    try:
        pyperclip.copy(password)
        print("✅ Password copied to clipboard!")
    except Exception:
        print("❌ Could not copy to clipboard (check pyperclip installation).")
    
    print("="*45 + "\n")

if __name__ == "__main__":
    main()