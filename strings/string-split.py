text = "Python is awesome"
words = text.split()
print("Words:", words)

print(text.rsplit("is", 1))  # ['Python ', ' awesome']
print(text.rsplit(" ", 1))  # ['Python is', 'awesome']
print(text.rsplit(" ", 2))  # ['Python', 'is', 'awesome']
print(text.rsplit(" ", 3))  # ['Python', 'is', 'awesome']

print(text.partition("is"))  # ('Python ', 'is', ' awesome')
print(text.partition(" "))  # ('Python', ' ', 'is awesome')
print(text.rpartition("is"))  # ('Python ', 'is', ' awesome')
print(text.rpartition(" "))  # ('Python is', ' ', 'awesome')