import re

text = "The quick brown fox"
pattern = r"quick"

match = re.match(pattern, text)
if match:
    print("Match found:", match.group())
else:
    print("No match")


fullmatch = re.fullmatch(pattern, text)
if fullmatch:
    print("Match found:", fullmatch.group())
else:
    print("No match")