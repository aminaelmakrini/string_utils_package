"""Tests voor string_utils package."""
import sys
sys.path.insert(0, '..')
from string_utils import (
 is_email, is_palindrome, is_strong_password,
 title_case, snake_case, camel_case,
 count_words, count_vowels
)
def test_validators():
 assert is_email("test@example.com") == True
 assert is_email("invalid") == False

 assert is_palindrome("racecar") == True
 assert is_palindrome("hello") == False

 assert is_strong_password("Weak1") == False # Te kort
 assert is_strong_password("Strong123") == True
def test_formatters():
 assert title_case("hello world") == "Hello World"
 assert snake_case("Hello World") == "hello_world"
 assert camel_case("hello world") == "helloWorld"
def test_analyzers():
 assert count_words("hello world") == 2
 assert count_vowels("hello") == 2
if __name__ == "__main__":
 test_validators()
 test_formatters()
 test_analyzers()
 print("All tests passed!")