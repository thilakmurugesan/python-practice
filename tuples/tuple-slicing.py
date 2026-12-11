servers = ("web", "database", "cache", "api")

print(servers[0])   # web
print(servers[1])   # database
print(servers[-1])  # api
print(servers[-2])  # cache

#tuple[start:end:step]
numbers = (10, 20, 30, 40, 50, 60)

print(numbers[1:4])  # (20, 30, 40)
print(numbers[:3])   # (10, 20, 30)
print(numbers[2:])   # (30, 40, 50, 60)
print(numbers[::2])  # (10, 30, 50)
print(numbers[::-1]) # Reversed tuple