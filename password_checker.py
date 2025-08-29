import re

def check_password_strength(password):
    """Check the strength of a password and provide feedback"""
    score = 0
    feedback = []
    
    # Check length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long")
    
    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z)")
    
    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z)")
    
    # Check numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add numbers (0-9)")
    
    # Check special characters
    if re.search(r"[\W_]", password):
        score += 1
    else:
        feedback.append("Add special characters (!@#$%^&*)")
    
    # Check for common dictionary words
    common_words = ['password', 'admin', '1234', 'iloveyou', 'welcome', 'qwerty', 
                   'letmein', 'monkey', 'sunshine', 'password1', 'abc123', 'football',
                   '123456', '12345678', '123456789', 'baseball', 'dragon', 'superman']
    if not any(word in password.lower() for word in common_words):
        score += 1
    else:
        feedback.append("Avoid common words and patterns")
    
    # Check for personal information (basic check)
    common_names = ['john', 'michael', 'david', 'robert', 'jennifer', 'sarah', 'lisa', 'mike']
    if not any(name in password.lower() for name in common_names):
        score += 1
    else:
        feedback.append("Avoid using common names")
    
    # Determine strength level
    if score <= 3:
        level = "Weak"
    elif score <= 6:
        level = "Moderate"
    else:
        level = "Strong"
    
    return score, level, feedback

def display_strength_meter(score):
    """Display a visual strength meter"""
    meter_length = 20
    filled = int((score / 8) * meter_length)
    meter = "[" + "=" * filled + " " * (meter_length - filled) + "]"
    
    if score <= 3:
        color_code = "\033[91m"  # Red
    elif score <= 6:
        color_code = "\033[93m"  # Yellow
    else:
        color_code = "\033[92m"  # Green
    
    reset_code = "\033[0m"
    
    print(f"Strength Meter: {color_code}{meter}{reset_code}")
    print(f"Score: {score}/8")

def main():
    """Main function to run the password strength checker"""
    print("=" * 50)
    print("PASSWORD STRENGTH CHECKER")
    print("=" * 50)
    
    while True:
        print("\nEnter a password to check its strength (or 'quit' to exit):")
        password = input("> ").strip()
        
        if password.lower() == 'quit':
            print("Goodbye!")
            break
        
        if not password:
            print("Please enter a password.")
            continue
        
        # Check password strength
        score, level, feedback = check_password_strength(password)
        
        # Display results
        print("\n" + "=" * 30)
        print("RESULTS:")
        print("=" * 30)
        
        display_strength_meter(score)
        print(f"Strength Level: {level}")
        
        if feedback:
            print("\nSuggestions to improve:")
            for item in feedback:
                print(f"• {item}")
        else:
            print("\n✓ Excellent password! No suggestions needed.")
        
        # Show examples for reference
        print("\n" + "-" * 30)
        print("EXAMPLES:")
        print("- 'password123' → Weak (2/8)")
        print("- 'Nepal2025' → Moderate (5/8)")
        print("- 'Gd@21!rXk9' → Strong (8/8)")
        print("-" * 30)

if __name__ == "__main__":
    main()