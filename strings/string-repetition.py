text = "Hi"

print(text * 1)  # Hi
print(text * 3)  # HiHiHi
print(text * 0)  # (prints nothing)
print(text * -1) # (prints nothing)
print(text * True)  # Hi
print(text * False) # (prints nothing)
print(text * 2.5) # TypeError: can't multiply sequence by non-int of type 'float'
print(text * 2.0) # TypeError: can't multiply sequence by non-int of type 'float'
print(text * "2") # TypeError: can't multiply sequence by non-int of type 'str'
print(text * None) # TypeError: can't multiply sequence by non-int of type 'NoneType'