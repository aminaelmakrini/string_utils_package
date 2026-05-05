def is_email(text):
 """Check of string een geldig email adres is."""
 return "@" in text and "." in text.split("@")[1]
def is_palindrome(text):
 """Check of string een palindroom is."""
 cleaned = text.lower().replace(" ", "")
 return cleaned == cleaned[::-1]
def is_strong_password(password):
 """
 Check of password sterk genoeg is.
 Criteria: min 8 chars, hoofdletter, kleine letter, cijfer
 """
 if len(password) < 8:
    return False
 has_upper = any(c.isupper() for c in password)
 has_lower = any(c.islower() for c in password)
 has_digit = any(c.isdigit() for c in password)
 return has_upper and has_lower and has_digit
