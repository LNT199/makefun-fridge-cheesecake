line = "You ate your sister's labelled cheesecake at 2:13, levelled the cut, and blamed the cat; I kept the empty box facing out, so breakfast now has a witness."
print(line)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(line)
except OSError:
    pass
