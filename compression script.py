#pasting logs or code, compress them first!
#@Author : Goutam Sahoo

import re

def compress(text):
    text = re.sub(r"\n{2,}", "\n", text)
    text = re.sub(r"//.*", "", text)
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    return text.strip()

with open("input.txt") as f:
    data = compress(f.read())

with open("compressed.txt", "w") as f:
    f.write(data)
