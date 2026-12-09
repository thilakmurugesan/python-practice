text = "Hello Python"

encoded = text.encode("utf-8")
print(encoded)
# b'Hello Python'

decoded = encoded.decode("utf-8")
print(decoded)
# Hello Python