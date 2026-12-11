numbers = (10, 20, 30, 40)

print(len(numbers))  # 4
print(max(numbers))  # 40
print(min(numbers))  # 10
print(sum(numbers))  # 100
print(sorted(numbers, reverse=True)) #returns a new sorted list in descending order: [40, 30, 20, 10]

names = ("John", "David", "Smith")
print(len(names))  # 3
print(max(names))  # Smith
print(min(names))  # John
print(sorted(names))  #returns a new sorted list in ascending order: ['David', 'John', 'Smith']
print(sorted(names, reverse=True))  #returns a new sorted list in descending order: ['Smith', 'John', 'David']
#print(sum(names))  # TypeError: unsupported operand type(s) for +: 'int' and 'str'
print(tuple(names)) # ('John', 'David', 'Smith') - returns a new tuple with the same elements