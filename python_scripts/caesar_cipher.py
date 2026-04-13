def caesar_cipher(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            # Determine ASCII offset
            offset = 65 if char.isupper() else 97

            # Shift character within alphabet range
            shifted = (ord(char) - offset + shift) % 26 + offset
            result += chr(shifted)
        else:
            # Keep non-letters unchanged
            result += char

    return result



        

#test the function
print(caesar_cipher("hello", 3))  # Should return "khoor"


