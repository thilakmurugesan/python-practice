# Hashable tuple
a = (10, 20, 30)
print(hash(a))

# Unhashable tuple
b = (10, [20, 30])
#print(hash(b))  # TypeError