def title_case(text):
 """Converteer naar Title Case."""
 return text.title()
def snake_case(text):
 """Converteer naar snake_case."""
 return text.lower().replace(" ", "_")
def camel_case(text):
 """Converteer naar camelCase."""
 words = text.split()
 return words[0].lower() + "".join(w.capitalize() for w in words[1:])