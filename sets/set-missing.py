# Exercise 6
production = {"api", "web", "database"}
staging = {"api", "web"}
# Find missing services
print(f"Production services: {production}")
print(f"Staging services: {staging}")
print(f"Missing services in staging: {production - staging}")
