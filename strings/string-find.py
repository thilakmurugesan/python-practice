text = "python programming"

print(text.index("pro"))       # 7
print(text.rindex("g"))      # 17

print(text.find("program"))     # 7
print(text.rfind("m"))        # 14

print(text.count("m"))          # 2

print(text.startswith("python")) # True
print(text.endswith("ing"))     # True