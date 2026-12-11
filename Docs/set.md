# Python Sets (`set`) --- Complete Guide

A **set** is a built-in Python collection used to store **unique,
hashable elements**. Sets are useful when you need to remove duplicates,
test membership quickly, or perform mathematical set operations.

The iteration order is not guaranteed.
- Does not support indexing.
- Automatically removes duplicates.
- Does not guarantee insertion order.

## 1. Creating sets

``` python
# Empty set ({} creates an empty dictionary, not a set)
empty_set = set()

# Set literal
numbers = {1, 2, 3, 4}
names = {"Ana", "Ben", "Cara"}

# Duplicates are automatically removed
values = {1, 2, 2, 3, 3}
print(values)  # {1, 2, 3} (display order may vary)

# Create a set from an iterable
letters = set("banana")
from_list = set([1, 2, 2, 3])
from_tuple = set((4, 5, 5))

# A set can contain mixed hashable types
mixed = {1, "hello", 3.14, (10, 20)}
```

**Important:** Set elements must be hashable. Numbers, strings, and
tuples containing only hashable values can be elements. Lists,
dictionaries, and other sets cannot be elements.

``` python
valid = {(1, 2), "hello"}
# invalid = {[1, 2]}  # TypeError: unhashable type: 'list'
```

## 2. Important properties

-   Sets contain no duplicate elements.
-   Sets are unordered: do not rely on their display or iteration order.
-   Sets are mutable, so you can add and remove elements.
-   Elements must be hashable.
-   Sets support membership tests with `in` and `not in`.
-   A `frozenset` is an immutable version of a set.

## 3. Adding elements

### `add()`

Adds one element. If the element already exists, the set remains
unchanged.

``` python
servers = {"web-01", "web-02"}
servers.add("web-03")
servers.add("web-01")
print(servers)
```

### `update()`

Adds all elements from one or more iterables.

``` python
servers = {"web-01"}
servers.update(["web-02", "web-03"])
servers.update(("web-04", "web-05"), {"web-06"})
print(servers)
```

`update()` accepts iterables such as lists, tuples, strings, and other
sets. A string is treated as an iterable of characters.

``` python
letters = {"a"}
letters.update("cat")  # Adds "c", "a", and "t"
```

## 4. Removing elements

  -----------------------------------------------------------------------
  Method                  What it does            If the item is missing
  ----------------------- ----------------------- -----------------------
  `remove(x)`             Removes `x`             Raises `KeyError`

  `discard(x)`            Removes `x`             Does nothing

  `pop()`                 Removes and returns an  Raises `KeyError` if
                          arbitrary element       empty

  `clear()`               Removes every element   No error
  -----------------------------------------------------------------------

``` python
items = {"a", "b", "c"}

items.remove("a")
items.discard("missing")

removed = items.pop()  # Which item is removed is not predictable
items.clear()
print(items)  # set()
```

Use `discard()` when an item may not exist and you do not want an
exception.

## 5. Membership and size

``` python
services = {"api", "database", "cache"}

print("api" in services)       # True
print("queue" not in services) # True
print(len(services))           # 3
```

Membership checks in sets are generally very efficient on average.

## 6. Mathematical set operations

Suppose:

``` python
production = {"api", "web", "database"}
staging = {"api", "web", "cache"}
```

### Union --- all distinct elements

`union()` or `|`

``` python
print(production.union(staging))
print(production | staging)
# {'api', 'web', 'database', 'cache'} (order may vary)
```

### Intersection --- elements common to both

`intersection()` or `&`

``` python
print(production.intersection(staging))
print(production & staging)
# {'api', 'web'}
```

### Difference --- elements in the left set but not the right

`difference()` or `-`

``` python
print(production.difference(staging))
print(production - staging)
# {'database'}
```

Difference is directional: `A - B` is not generally the same as `B - A`.

### Symmetric difference --- elements in either set, but not both

`symmetric_difference()` or `^`

``` python
print(production.symmetric_difference(staging))
print(production ^ staging)
# {'database', 'cache'}
```

### Quick reference

  Operation              Method                        Operator
  ---------------------- ----------------------------- ----------
  Union                  `A.union(B)`                  `A \| B`
  Intersection           `A.intersection(B)`           `A & B`
  Difference             `A.difference(B)`             `A - B`
  Symmetric difference   `A.symmetric_difference(B)`   `A ^ B`

The operator forms require set-like operands. The methods can accept
other iterables in many cases.

## 7. Updating a set with set operations

These methods modify the original set:

  ----------------------------------------------------------------------------------
  Method                             Operator                Effect
  ---------------------------------- ----------------------- -----------------------
  `update(B)`                        `\|=`                   Add all elements from B

  `intersection_update(B)`           `&=`                    Keep only common
                                                             elements

  `difference_update(B)`             `-=`                    Remove elements found
                                                             in B

  `symmetric_difference_update(B)`   `^=`                    Keep elements found in
                                                             exactly one set
  ----------------------------------------------------------------------------------

``` python
a = {1, 2, 3}
a.update({3, 4})
print(a)  # {1, 2, 3, 4}

a.intersection_update({2, 3, 5})
print(a)  # {2, 3}

a.difference_update({3})
print(a)  # {2}

a.symmetric_difference_update({2, 7})
print(a)  # {7}
```

## 8. Set relationship checks

### `issubset()`

Checks whether every element of one set is present in another.

``` python
required = {"read", "write"}
granted = {"read", "write", "deploy"}

print(required.issubset(granted))  # True
print(required <= granted)         # True
print(required < granted)          # True: proper subset
```

### `issuperset()`

Checks whether a set contains every element of another set.

``` python
print(granted.issuperset(required))  # True
print(granted >= required)           # True
```

### `isdisjoint()`

Returns `True` when two sets have no common elements.

``` python
team_a = {"alice", "bob"}
team_b = {"carol", "dave"}

print(team_a.isdisjoint(team_b))  # True
```

Relationship operators:

-   `A <= B`: A is a subset of B, including equality.
-   `A < B`: A is a proper subset of B.
-   `A >= B`: A is a superset of B, including equality.
-   `A > B`: A is a proper superset of B.
-   `A == B`: both sets contain the same elements.

## 9. Copying a set

``` python
original = {1, 2, 3}
copied = original.copy()

copied.add(4)
print(original)  # {1, 2, 3}
print(copied)    # {1, 2, 3, 4}
```

Assignment does not create a copy:

``` python
a = {1, 2}
b = a
b.add(3)
print(a)  # {1, 2, 3}; a and b refer to the same set
```

## 10. Looping through a set

``` python
environments = {"dev", "test", "prod"}

for environment in environments:
    print(environment)
```

The order is not guaranteed. If you need predictable sorted output:

``` python
for environment in sorted(environments):
    print(environment)
```

## 11. Set comprehensions

A set comprehension creates a set using an expression and optional
condition.

``` python
numbers = [1, 2, 2, 3, 4, 4, 5]

squares = {n * n for n in numbers}
print(squares)  # {1, 4, 9, 16, 25}

even_squares = {n * n for n in numbers if n % 2 == 0}
print(even_squares)  # {4, 16}
```

Syntax:

``` python
{expression for item in iterable if condition}
```

## 12. Converting between collections

``` python
items = ["api", "web", "api", "worker"]

unique_items = set(items)
print(unique_items)

back_to_list = list(unique_items)
sorted_list = sorted(unique_items)
```

Converting to a set removes duplicates but loses the original ordering.
If you need to remove duplicates while preserving first-seen order, use:

``` python
unique_in_order = list(dict.fromkeys(items))
print(unique_in_order)  # ['api', 'web', 'worker']
```

## 13. Immutable sets: `frozenset`

A `frozenset` cannot be changed after creation. It supports set
operations and can itself be used as an element of another set or as a
dictionary key.

``` python
permissions = frozenset({"read", "write"})
print("read" in permissions)

# permissions.add("admin")  # AttributeError
```

Create a set containing frozensets:

``` python
groups = {
    frozenset({"alice", "bob"}),
    frozenset({"carol", "dave"})
}
```

A normal mutable set cannot be an element of another set.

## 14. Built-in functions commonly used with sets

  Function          Purpose                             Example
  ----------------- ----------------------------------- ---------------------
  `set(iterable)`   Create a set                        `set([1, 1, 2])`
  `len(s)`          Number of elements                  `len({1, 2})`
  `min(s)`          Smallest element                    `min({4, 2, 8})`
  `max(s)`          Largest element                     `max({4, 2, 8})`
  `sum(s)`          Sum numeric elements                `sum({1, 2, 3})`
  `sorted(s)`       Return a sorted list                `sorted({3, 1, 2})`
  `any(s)`          Whether any element is truthy       `any({0, 1})`
  `all(s)`          Whether all elements are truthy     `all({1, 2})`
  `enumerate(s)`    Index/value pairs while iterating   `enumerate(s)`

`min()`, `max()`, and `sum()` require compatible values. `sum()` is
intended for numeric values.

## 15. Complete set method reference

  --------------------------------------------------------------------------
  Method                                 Description
  -------------------------------------- -----------------------------------
  `add(elem)`                            Add one element

  `clear()`                              Remove all elements

  `copy()`                               Return a shallow copy

  `difference(*others)`                  Return elements not in the other
                                         iterables

  `difference_update(*others)`           Remove elements found in the other
                                         iterables

  `discard(elem)`                        Remove an element if present

  `intersection(*others)`                Return common elements

  `intersection_update(*others)`         Keep only common elements

  `isdisjoint(other)`                    Check whether there are no common
                                         elements

  `issubset(other)`                      Check whether this set is a subset

  `issuperset(other)`                    Check whether this set is a
                                         superset

  `pop()`                                Remove and return an arbitrary
                                         element

  `remove(elem)`                         Remove an element; raise `KeyError`
                                         if absent

  `symmetric_difference(other)`          Return elements in exactly one
                                         operand

  `symmetric_difference_update(other)`   Update with the symmetric
                                         difference

  `union(*others)`                       Return all distinct elements

  `update(*others)`                      Add elements from the other
                                         iterables
  --------------------------------------------------------------------------

## 16. Common mistakes

1.  **Using `{}` for an empty set.** It creates an empty dictionary. Use
    `set()`.
2.  **Expecting a fixed order.** Sets are unordered. Use
    `sorted(my_set)` when order matters.
3.  **Indexing a set.** `my_set[0]` is invalid. Convert to a list if
    positional access is needed, but remember the order is not
    meaningful unless sorted.
4.  **Adding a list or dictionary.** These are unhashable. Add a tuple
    of hashable values or use another data structure.
5.  **Confusing `remove()` and `discard()`.** `remove()` raises an error
    if absent; `discard()` does not.
6.  **Confusing `update()` and `add()`.** `add()` inserts one element;
    `update()` iterates over its input.
7.  **Assuming `pop()` removes the last element.** It removes an
    arbitrary element.
8.  **Using `+` for union.** Use `|` or `.union()`.

## 17. Practical SRE / DevOps examples

### Example A: Find duplicate log messages

``` python
logs = [
    "ERROR: Database unavailable",
    "INFO: API started",
    "ERROR: Database unavailable",
    "WARNING: High CPU"
]

unique_logs = set(logs)
print("Unique log messages:", unique_logs)
print("Duplicate count:", len(logs) - len(unique_logs))
```

### Example B: Find services missing from staging

``` python
production_services = {"api", "web", "database", "cache"}
staging_services = {"api", "web", "cache"}

missing_in_staging = production_services - staging_services
print("Missing in staging:", missing_in_staging)
# {'database'}
```

### Example C: Compare deployed services

``` python
old_deployment = {"api", "web", "worker"}
new_deployment = {"api", "web", "scheduler"}

added = new_deployment - old_deployment
removed = old_deployment - new_deployment
unchanged = old_deployment & new_deployment

print("Added:", added)
print("Removed:", removed)
print("Unchanged:", unchanged)
```

### Example D: Check required permissions

``` python
required_permissions = {"read", "write"}
user_permissions = {"read", "write", "deploy"}

if required_permissions.issubset(user_permissions):
    print("Access check passed")
else:
    print("Missing required permissions")
```

### Example E: Find hosts common to two inventories

``` python
inventory_a = {"host-01", "host-02", "host-03"}
inventory_b = {"host-02", "host-03", "host-04"}

common_hosts = inventory_a & inventory_b
print("Common hosts:", common_hosts)
```

## 19. Quick cheat sheet

``` python
s = {1, 2, 3}

s.add(4)                  # Add one item
s.update([4, 5, 6])       # Add multiple items
s.remove(2)               # Remove; error if missing
s.discard(99)             # Remove safely
s.pop()                   # Remove arbitrary item
s.clear()                 # Empty the set

len(s)                    # Number of elements
3 in s                    # Membership test

A | B                     # Union
A & B                     # Intersection
A - B                     # Difference
A ^ B                     # Symmetric difference

A.issubset(B)             # Is A contained in B?
A.issuperset(B)           # Does A contain B?
A.isdisjoint(B)           # No common elements?
A.copy()                  # Shallow copy
frozenset(A)              # Immutable set
```

## 20. Key takeaway

Use a **set** when uniqueness and membership checks matter, or when
comparing groups of values. Use a **list** when order and positional
access matter. Use a **tuple** for a fixed, ordered collection. Use a
**dictionary** for key-value relationships.

For more details, see the official Python documentation:
https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset-types
