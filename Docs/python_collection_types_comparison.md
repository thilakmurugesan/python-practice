# Python Collection Types: List, Tuple, Set, Frozen Set, and Dictionary

Python provides five commonly used built-in collection types. They
differ in ordering, mutability, duplicate handling, and how you access
their elements.

## 1. At-a-glance comparison

  ----------------------------------------------------------------------------------
  Feature     List         Tuple       Set          Frozen Set      Dictionary
  ----------- ------------ ----------- ------------ --------------- ----------------
  Syntax      `[]`         `()`        `{}` or      `frozenset()`   `{key: value}`
                                       `set()`                      

  Ordered     Yes          Yes         No           No guaranteed   Yes (insertion
                                       guaranteed   order           order)
                                       order                        

  Mutable     Yes          No          Yes          No              Yes

  Allows      Yes          Yes         No           No              Keys: no;
  duplicate                                                         values: yes
  elements                                                          

  Access by   Yes          Yes         No           No              Access by key
  index                                                             

  Slicing     Yes          Yes         No           No              No

  Stores      No           No          No           No              Yes
  key-value                                                         
  pairs                                                             

  Hashable    No           Only if all No           Yes, if all     No
                           elements                 elements are    
                           are                      hashable        
                           hashable                                 

  Common use  Changeable   Fixed       Unique items Immutable set   Lookups and
              sequence     sequence    and set      of unique items structured
                                       operations                   records
  ----------------------------------------------------------------------------------

**Important notes**

-   A dictionary preserves insertion order in modern Python (Python
    3.7+).
-   Sets and frozensets do not provide a guaranteed element order.
-   An empty set is created with `set()`, not `{}`. `{}` creates an
    empty dictionary.
-   A tuple is hashable only when all of its elements are hashable.
-   Dictionary keys must be hashable; dictionary values can be any type.

## 2. Examples

### List

A list is ordered, mutable, and allows duplicates.

``` python
servers = ["web-01", "db-01", "web-01"]

servers.append("cache-01")
print(servers)
# ['web-01', 'db-01', 'web-01', 'cache-01']

print(servers[0])
# web-01
```

### Tuple

A tuple is ordered and allows duplicates, but cannot be changed after
creation.

``` python
server_config = ("web-01", 8080, "production")

print(server_config[0])
# web-01
```

A tuple containing one item needs a trailing comma:

``` python
single_item = ("web-01",)
```

### Set

A set is mutable and stores unique, hashable elements. It is useful for
removing duplicates and performing set operations.

``` python
servers = {"web-01", "db-01", "web-01"}

servers.add("cache-01")
print(servers)
# Contains: web-01, db-01, cache-01 (order is not guaranteed)
```

### Frozen set

A frozenset is an immutable set. It supports set operations but does not
allow adding or removing elements.

``` python
allowed_ports = frozenset([22, 80, 443, 80])

print(allowed_ports)
# frozenset({22, 80, 443}) (display order may vary)
```

### Dictionary

A dictionary stores key-value pairs. Keys are unique and hashable;
values may be duplicated.

``` python
server = {
    "name": "web-01",
    "role": "frontend",
    "port": 8080
}

print(server["role"])
# frontend

server["environment"] = "production"
```

## 3. Common operations

  -------------------------------------------------------------------------------------------------------
  Operation    List              Tuple             Set               Frozen Set        Dictionary
  ------------ ----------------- ----------------- ----------------- ----------------- ------------------
  Add an item  `append(x)`       Not supported     `add(x)`          Not supported     `d[key] = value`

  Remove an    `remove(x)`       Not supported     `remove(x)`       Not supported     `pop(key)`
  item                                                                                 

  Get number   `len(x)`          `len(x)`          `len(x)`          `len(x)`          `len(x)`
  of items                                                                             

  Check        `x in items`      `x in items`      `x in items`      `x in items`      `key in d`
  membership                                                                           

  Iterate      `for item in x`   `for item in x`   `for item in x`   `for item in x`   `for key in d`

  Combine      `+`               `+`               `union()` / `|`   `union()` / `|`   `update()` / `|`
  -------------------------------------------------------------------------------------------------------

Note: `remove()` raises an error if the item or key is missing. For
sets, `discard()` removes an item without raising an error when it is
absent.

## 4. Which type should you use?

  -----------------------------------------------------------------------
  Scenario                Recommended type        Reason
  ----------------------- ----------------------- -----------------------
  A sequence of server IP List                    Ordered and editable
  addresses that may                              
  change                                          

  Fixed configuration     Tuple                   Ordered and immutable
  values such as                                  
  coordinates or a                                
  host-port pair                                  

  A collection of unique  Set                     Automatically keeps
  server names                                    unique elements

  A fixed collection of   Frozen Set              Unique and immutable
  allowed permissions                             

  Server configuration    Dictionary              Clear key-value lookups
  with fields such as                             
  name, role, and port                            
  -----------------------------------------------------------------------

## 5. Quick memory guide

-   **List:** ordered + mutable + duplicates allowed.
-   **Tuple:** ordered + immutable + duplicates allowed.
-   **Set:** mutable + unique elements + no indexing.
-   **Frozen set:** immutable + unique elements + no indexing.
-   **Dictionary:** insertion-ordered mapping + mutable + unique keys.

## 6. Practice questions

1.  Which collection allows duplicates but cannot be modified?
2.  Which collection automatically keeps only unique elements?
3.  Which collection stores key-value pairs?
4.  What is the difference between a set and a frozenset?
5.  How do you create an empty set?

### Answers

1.  Tuple.
2.  Set (or frozenset, if an immutable collection is needed).
3.  Dictionary.
4.  A set is mutable; a frozenset is immutable.
5.  `set()`.

------------------------------------------------------------------------

**Learning tip:** Practice creating each type, adding or removing
elements where allowed, checking membership, and iterating over its
contents. These operations appear frequently in Python scripting, DevOps
automation, and SRE interview exercises.
