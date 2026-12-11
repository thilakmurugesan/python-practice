# Exercise 4
environments = {"dev", "prod", "test", "staging"}
# Safely discard "test"
print(f"Before discard: {environments}")
environments.discard("test")
print(f"After discard: {environments}")