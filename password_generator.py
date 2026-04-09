import random
import string
import secrets

class PasswordGenerator:
    def __init__(self):
        # Character sets
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
    def generate_password(self, length=12, use_uppercase=True, use_digits=True, 
                          use_symbols=True, exclude_ambiguous=False):
        """
        Generate a random password with specified criteria.
        
        Args:
            length (int): Length of the password (default: 12)
            use_uppercase (bool): Include uppercase letters (default: True)
            use_digits (bool): Include digits (default: True)
            use_symbols (bool): Include symbols (default: True)
            exclude_ambiguous (bool): Exclude ambiguous characters (default: False)
        
        Returns:
            str: Generated password
        """
        if length < 4:
            raise ValueError("Password length should be at least 4 characters")
        
        # Build character pool
        char_pool = self.lowercase
        
        if use_uppercase:
            char_pool += self.uppercase
        if use_digits:
            char_pool += self.digits
        if use_symbols:
            char_pool += self.symbols
            
        # Remove ambiguous characters if requested
        if exclude_ambiguous:
            ambiguous = "Il1O0"
            char_pool = ''.join(c for c in char_pool if c not in ambiguous)
        
        # Ensure at least one character from each selected category
        password = []
        
        # Add one character from each selected category
        password.append(secrets.choice(self.lowercase))
        
        if use_uppercase:
            password.append(secrets.choice(self.uppercase))
        if use_digits:
            password.append(secrets.choice(self.digits))
        if use_symbols:
            password.append(secrets.choice(self.symbols))
        
        # Fill the rest randomly
        for _ in range(length - len(password)):
            password.append(secrets.choice(char_pool))
        
        # Shuffle the password to avoid predictable patterns
        random.shuffle(password)
        
        return ''.join(password)
    
    def generate_memorable_password(self, num_words=4, separator='-', 
                                    add_numbers=True, capitalize=True):
        """
        Generate a memorable passphrase using random words.
        
        Args:
            num_words (int): Number of words in the passphrase
            separator (str): Separator between words
            add_numbers (bool): Add numbers at the end
            capitalize (bool): Capitalize each word
        
        Returns:
            str: Memorable passphrase
        """
        # Common word list (you can expand this or load from a file)
        word_list = [
            'apple', 'mountain', 'river', 'forest', 'ocean', 'thunder', 'cloud',
            'butterfly', 'eagle', 'tiger', 'lion', 'dragon', 'phoenix', 'star',
            'moon', 'sun', 'galaxy', 'nebula', 'crystal', 'emerald', 'sapphire',
            'ruby', 'diamond', 'silver', 'gold', 'bronze', 'shadow', 'light',
            'storm', 'breeze', 'flower', 'garden', 'meadow', 'valley', 'peak'
        ]
        
        words = random.sample(word_list, num_words)
        
        if capitalize:
            words = [word.capitalize() for word in words]
        
        passphrase = separator.join(words)
        
        if add_numbers:
            # Add 2-4 random numbers at the end
            numbers = ''.join(str(random.randint(0, 9)) for _ in range(random.randint(2, 4)))
            passphrase += numbers
        
        return passphrase
    
    def generate_pin(self, length=4):
        """
        Generate a numeric PIN code.
        
        Args:
            length (int): Length of the PIN (default: 4)
        
        Returns:
            str: PIN code
        """
        if length < 1:
            raise ValueError("PIN length should be at least 1")
        
        pin = ''.join(str(secrets.randbelow(10)) for _ in range(length))
        return pin
    
    def check_password_strength(self, password):
        """
        Evaluate password strength.
        
        Args:
            password (str): Password to check
        
        Returns:
            dict: Password strength assessment
        """
        score = 0
        feedback = []
        
        # Length check
        if len(password) >= 12:
            score += 2
            feedback.append("✓ Good length (12+ characters)")
        elif len(password) >= 8:
            score += 1
            feedback.append("⚠ Acceptable length (8-11 characters)")
        else:
            feedback.append("✗ Too short (less than 8 characters)")
        
        # Character variety checks
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in self.symbols for c in password)
        
        if has_upper and has_lower:
            score += 1
            feedback.append("✓ Has both uppercase and lowercase")
        else:
            feedback.append("✗ Missing uppercase or lowercase")
            
        if has_digit:
            score += 1
            feedback.append("✓ Contains numbers")
        else:
            feedback.append("✗ No numbers")
            
        if has_symbol:
            score += 1
            feedback.append("✓ Contains symbols")
        else:
            feedback.append("✗ No symbols")
        
        # Determine strength level
        if score >= 5:
            strength = "Very Strong"
        elif score >= 4:
            strength = "Strong"
        elif score >= 3:
            strength = "Moderate"
        elif score >= 2:
            strength = "Weak"
        else:
            strength = "Very Weak"
            
        return {
            'strength': strength,
            'score': score,
            'feedback': feedback,
            'length': len(password)
        }

def main():
    """Interactive password generator interface"""
    generator = PasswordGenerator()
    
    while True:
        print("\n" + "="*50)
        print("🔐 PASSWORD GENERATOR")
        print("="*50)
        print("1. Generate standard password")
        print("2. Generate memorable passphrase")
        print("3. Generate PIN code")
        print("4. Check password strength")
        print("5. Exit")
        
        choice = input("\nSelect an option (1-5): ").strip()
        
        if choice == '1':
            print("\n--- Standard Password Options ---")
            try:
                length = int(input("Password length (default 12): ") or "12")
                use_upper = input("Include uppercase? (y/n, default y): ").lower() != 'n'
                use_digits = input("Include digits? (y/n, default y): ").lower() != 'n'
                use_symbols = input("Include symbols? (y/n, default y): ").lower() != 'n'
                exclude_ambiguous = input("Exclude ambiguous characters (Il1O0)? (y/n, default n): ").lower() == 'y'
                
                password = generator.generate_password(
                    length, use_upper, use_digits, use_symbols, exclude_ambiguous
                )
                print(f"\n✅ Generated Password: {password}")
                
                # Check strength of generated password
                strength = generator.check_password_strength(password)
                print(f"📊 Password Strength: {strength['strength']}")
                
            except ValueError as e:
                print(f"❌ Error: {e}")
                
        elif choice == '2':
            print("\n--- Memorable Passphrase Options ---")
            try:
                num_words = int(input("Number of words (default 4): ") or "4")
                separator = input("Word separator (default '-'): ") or "-"
                add_numbers = input("Add numbers at end? (y/n, default y): ").lower() != 'n'
                capitalize = input("Capitalize words? (y/n, default y): ").lower() != 'n'
                
                passphrase = generator.generate_memorable_password(
                    num_words, separator, add_numbers, capitalize
                )
                print(f"\n✅ Generated Passphrase: {passphrase}")
                
                # Check strength
                strength = generator.check_password_strength(passphrase)
                print(f"📊 Password Strength: {strength['strength']}")
                
            except ValueError as e:
                print(f"❌ Error: {e}")
                
        elif choice == '3':
            print("\n--- PIN Generation ---")
            try:
                length = int(input("PIN length (default 4): ") or "4")
                pin = generator.generate_pin(length)
                print(f"\n✅ Generated PIN: {pin}")
                print("⚠️  Note: PINs are less secure than complex passwords!")
                
            except ValueError as e:
                print(f"❌ Error: {e}")
                
        elif choice == '4':
            password = input("\nEnter password to check: ")
            result = generator.check_password_strength(password)
            
            print(f"\n📊 Password Analysis:")
            print(f"Strength: {result['strength']}")
            print(f"Length: {result['length']} characters")
            print("\nFeedback:")
            for item in result['feedback']:
                print(f"  {item}")
                
        elif choice == '5':
            print("\n👋 Goodbye! Stay secure!")
            break
            
        else:
            print("\n❌ Invalid option. Please choose 1-5")

if __name__ == "__main__":
    main()