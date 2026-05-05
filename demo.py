"""Demo van string_utils package."""
from string_utils import *
print("=== Validators ===")
print(f"is_email('test@ap.be'): {is_email('test@ap.be')}")
print(f"is_palindrome('racecar'): {is_palindrome('racecar')}")
print(f"is_strong_password('Test123'): {is_strong_password('Test123')}")
print("\n=== Formatters ===")
print(f"title_case('hello world'): {title_case('hello world')}")
print(f"snake_case('Hello World'): {snake_case('Hello World')}")
print(f"camel_case('hello world'): {camel_case('hello world')}")
print("\n=== Analyzers ===")
text = "Hello beautiful world"
print(f"count_words('{text}'): {count_words(text)}")
print(f"count_vowels('{text}'): {count_vowels(text)}")
print(f"most_common_char('{text}'): {most_common_char(text)}")