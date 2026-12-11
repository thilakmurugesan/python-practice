# Exercise 7
numbers = [1, 2, 2, 3, 4, 4, 5, 6]
# Build a set of squares for unique even numbers

print({x**2 for x in set(numbers) if x % 2 == 0})