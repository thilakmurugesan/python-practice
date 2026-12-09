text = "hello"

table = str.maketrans("helo", "1234")

print(text.translate(table))
# 34443


text = "hello, world!"

table = str.maketrans("", "", ",!")

print(text.translate(table))
# hello world