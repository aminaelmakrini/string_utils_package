def count_words(text):
 """Tel aantal woorden."""
 return len(text.split())
def count_vowels(text):
 """Tel aantal klinkers."""
 vowels = "aeiouAEIOU"
 return sum(1 for char in text if char in vowels)
def most_common_char(text):
 """Vind meest voorkomende karakter."""
 if not text:
    return None
 char_count = {}
 for char in text.lower():
    if char.isalpha():
        char_count[char] = char_count.get(char, 0) + 1
 return max(char_count, key=char_count.get) if char_count else None