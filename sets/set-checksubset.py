# Exercise 5
required = {"read", "write"}
granted = {"read", "write", "admin"}
# Check subset
print(f"Required permissions: {required}")
print(f"Granted permissions: {granted}")
print(f"Is required a subset of granted? {required.issubset(granted)}")