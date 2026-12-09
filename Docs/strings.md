# Strings

**1. String Data Type in Python:**

- In Python, a string is a sequence of characters, enclosed within single (' '), double (" "), or triple (''' ''' or """ """) quotes.
- Strings are immutable, meaning you cannot change the characters within a string directly. Instead, you create new strings.
- You can access individual characters in a string using indexing, e.g., `my_string[0]` will give you the first character.
- Strings support various built-in methods, such as `len()`, `upper()`, `lower()`, `strip()`, `replace()`, and more, for manipulation.

**2. String Manipulation and Formatting:**

- Concatenation: You can combine strings using the `+` operator.
- Substrings: Use slicing to extract portions of a string, e.g., `my_string[2:5]` will extract characters from the 2nd to the 4th position.
- String interpolation: Python supports various ways to format strings, including f-strings (f"...{variable}..."), %-formatting ("%s %d" % ("string", 42)), and `str.format()`.
- Escape sequences: Special characters like newline (\n), tab (\t), and others are represented using escape sequences.
- String methods: Python provides many built-in methods for string manipulation, such as `split()`, `join()`, and `startswith()`.



## Common Escape Sequences

| Escape sequence | Meaning | Example |
|---|---|---|
| `\n` | Starts a new line | `print("Hello\nPython")` |
| `\t` | Inserts a horizontal tab | `print("Name:\tJohn")` |
| `\\` | Represents a backslash | `print("C:\\Users\\User1")` |
| `\'` | Represents a single quote | `print('It\'s Python')` |
| `\"` | Represents a double quote | `print("Say \"Hello\"")` |
| `\r` | Moves the cursor to the start of the line | `print("Hello\rPython")` |
| `\b` | Applies a backspace | `print("Hello\bPython")` |
| `\f` | Inserts a form-feed character | `print("Hello\fPython")` |
| `\v` | Inserts a vertical-tab character | `print("Hello\vPython")` |
| `\0` | Represents a null character | `print("Hello\0Python")` |
| `\ooo` | Character represented by an octal value | `print("\101")` produces `A` |
| `\xhh` | Character represented by a two-digit hexadecimal value | `print("\x41")` produces `A` |
| `\uXXXX` | Unicode character represented by four hexadecimal digits | `print("\u263A")` |
| `\UXXXXXXXX` | Unicode character represented by eight hexadecimal digits | `print("\U0001F600")` |

Prefix a string with `r` to create a raw string. In a raw string, escape sequences are not interpreted:

```python
path = r"C:\Users\User1"
print(path)
```

## String-Related Built-in Functions

| Function | Purpose | Example | Result |
|---|---|---|---|
| `len()` | Returns the number of characters in a string | `len("Python")` | `6` |
| `str()` | Converts a value to a string | `str(123)` | `"123"` |
| `ord()` | Returns the Unicode code point of a character | `ord("A")` | `65` |
| `chr()` | Converts a Unicode code point to a character | `chr(65)` | `"A"` |
| `min()` | Returns the smallest character by code point | `min("abc")` | `"a"` |
| `max()` | Returns the largest character by code point | `max("abc")` | `"c"` |
| `sorted()` | Returns the characters in sorted order as a list | `sorted("cab")` | `['a', 'b', 'c']` |
| `reversed()` | Returns an iterator that traverses characters in reverse | `list(reversed("abc"))` | `['c', 'b', 'a']` |
| `enumerate()` | Returns character positions and characters | `list(enumerate("cat"))` | `[(0, 'c'), (1, 'a'), (2, 't')]` |
| `any()` | Checks whether at least one character is truthy | `any("abc")` | `True` |
| `all()` | Checks whether every character is truthy | `all("abc")` | `True` |


## String Methods by Category

| Category | Methods |
|---|---|
| Case conversion | `upper()`, `lower()`, `capitalize()`, `title()`, `swapcase()`, `casefold()` |
| Whitespace removal | `strip()`, `lstrip()`, `rstrip()` |
| Prefix/suffix removal | `removeprefix()`, `removesuffix()` |
| Searching | `find()`, `rfind()`, `index()`, `rindex()`, `count()` |
| Checking prefix/suffix | `startswith()`, `endswith()` |
| Replacing | `replace()` |
| Splitting | `split()`, `rsplit()`, `splitlines()` |
| Joining | `join()` |
| Partitioning | `partition()`, `rpartition()` |
| Validation | `isalpha()`, `isdigit()`, `isdecimal()`, `isnumeric()`, `isalnum()`, `isspace()` |
| Case validation | `islower()`, `isupper()`, `istitle()` |
| Other validation | `isidentifier()`, `isprintable()`, `isascii()` |
| Formatting | `format()`, `format_map()` |
| Alignment | `center()`, `ljust()`, `rjust()`, `zfill()` |
| Tabs | `expandtabs()` |
| Translation | `maketrans()`, `translate()` |
| Encoding | `encode()` |

Note: `maketrans()` is a static method of `str`; `translate()` is called on a string.