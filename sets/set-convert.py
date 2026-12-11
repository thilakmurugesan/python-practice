# Exercise 2
values = [10, 20, 10, 30, 20, 40]
# Convert to a set
print(f"Original values: {values}")
unique_values = set(values)
print(f"Unique values: {unique_values}")
print(f"Type of unique_values: {type(unique_values)}")
print(f"Length of unique_values: {len(unique_values)}")
print(f"{"unique_values[0]": unique_values[0]}")  # This will raise an error because sets are unordered