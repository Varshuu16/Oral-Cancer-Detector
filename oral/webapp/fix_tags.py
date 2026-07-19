import re

path = r"d:\AI\oral\webapp\templates\result.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

def fix_vars(m):
    inner = m.group(1).replace("\r", " ").replace("\n", " ")
    inner = re.sub(r'\s+', ' ', inner)
    return "{{" + inner + "}}"

text = re.sub(r'\{\{([^}]+)\}\}', fix_vars, text, flags=re.DOTALL)

def fix_tags(m):
    inner = m.group(1).replace("\r", " ").replace("\n", " ")
    inner = re.sub(r'\s+', ' ', inner)
    return "{%" + inner + "%}"

text = re.sub(r'\{%([^%]+)%\}', fix_tags, text, flags=re.DOTALL)

with open(path, "w", encoding="utf-8") as f:
    f.write(text)
print("Template tags fixed.")
