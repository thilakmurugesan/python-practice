text = "   Some spaces around   "

print("Left stripped text:", text.lstrip())
print("Right stripped text:", text.rstrip())
print("Both sides stripped text:", text.strip())
print("Original text:", text)


print("https://site.com".removeprefix("https://"))
print("file.txt".removesuffix(".txt"))

text = "***Python***"

print(text.strip("*"))
# Python