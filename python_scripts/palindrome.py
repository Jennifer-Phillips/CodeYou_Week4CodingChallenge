def is_palindrome(text):
    # Lowercase
    normalized = text.lower()

    # Remove non-alphanumeric characters
    normalized = "".join(char for char in normalized if char.isalnum())
    
    # Reverse text
    reversed_text = normalized[::-1]
    
    # Compare
    return normalized == reversed_text

# Test the function
print(is_palindrome("Jennifer"))  # Should return False
print(is_palindrome("Racecar"))  # Should return True



