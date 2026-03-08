# Part C --- Interview Ready

## Q1: Conceptual --- Time Complexity of `dict` Operations

### Dictionary Operation Complexity

  Operation                   Average Case   Worst Case
  --------------------------- -------------- ------------
  Lookup (`d[key]`)           O(1)           O(n)
  Insert (`d[key] = value`)   O(1)           O(n)
  Delete (`del d[key]`)       O(1)           O(n)

### Why is the Average Case O(1)?

Python dictionaries are implemented using **hash tables**.

Steps: 1. The key is passed through a **hash function**. 2. The hash
produces an integer. 3. That integer determines the **index in the hash
table** where the value is stored.

Because this index is computed directly, lookup is **constant time**.

Example:

    hash("apple") → index 42

The value can be accessed immediately without scanning the entire
structure.

------------------------------------------------------------------------

### What Causes Worst Case O(n)?

Worst case happens due to **hash collisions**.

A collision occurs when multiple keys produce the **same hash index**.

Example:

    hash(key1) → 10
    hash(key2) → 10
    hash(key3) → 10

Now Python must scan through all collided entries.

This turns lookup into **linear search O(n)**.

Python reduces this risk using:

-   good hash functions
-   dynamic resizing
-   open addressing

------------------------------------------------------------------------

### Hashing of Integers vs Strings

#### Integer Hashing

For integers, Python uses the integer value itself as the hash.

    hash(10) → 10

This makes integer hashing extremely fast.

------------------------------------------------------------------------

#### String Hashing

Strings require computing a polynomial rolling hash.

Example conceptually:

    hash("cat") =
    (ord('c') * p^2 +
     ord('a') * p^1 +
     ord('t') * p^0) mod table_size

Python also randomizes string hashing to prevent **hash collision
attacks**.

------------------------------------------------------------------------

### When to Use a `dict` Instead of a `list`

Use a dictionary when:

  Situation                Reason
  ------------------------ ---------------------
  Fast lookup needed       O(1) access
  Mapping keys to values   natural structure
  Counting frequencies     easy updates
  Indexing data            efficient retrieval

Use a list when:

  Situation               Reason
  ----------------------- ----------------------
  Order matters           lists maintain order
  Sequential processing   iteration efficient
  Small datasets          simpler structure

Example:

``` python
# Dictionary lookup
student_grades = {"Amit": 90, "Priya": 95}
print(student_grades["Amit"])
```

------------------------------------------------------------------------

# Q2: Coding --- Group Anagrams

Two words are anagrams if they contain the same characters in different
order.

Example:

    eat, tea, ate

All share the same sorted signature:

    "aet"

### Implementation

``` python
from collections import defaultdict
from typing import List, Dict


def group_anagrams(words: List[str]) -> Dict[str, List[str]]:
    """
    Group words by anagram signature.

    Args:
        words: List of input words

    Returns:
        Dictionary mapping sorted character signature to list of words
    """

    groups = defaultdict(list)

    for word in words:
        key = "".join(sorted(word))
        groups[key].append(word)

    return dict(groups)
```

### Example

``` python
group_anagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat'])
```

Output:

    {
     'aet': ['eat', 'tea', 'ate'],
     'ant': ['tan', 'nat'],
     'abt': ['bat']
    }

Time complexity:

    O(n * k log k)

Where:

-   `n` = number of words
-   `k` = average word length

Sorting each word dominates the cost.

------------------------------------------------------------------------

# Q3: Debug / Analyze

### Original Code

``` python
def char_freq(text):
    freq = {}
    for char in text:
        freq[char] += 1
    sorted_freq = sorted(freq, key=freq.get, reverse=True)
    return sorted_freq
```

### Bug 1 --- `KeyError`

Problem:

    freq[char] += 1

The key does not exist the first time the character appears.

Fix:

    freq[char] = freq.get(char, 0) + 1

------------------------------------------------------------------------

### Bug 2 --- Incorrect Return Value

    sorted(freq, key=freq.get)

This returns **only the keys**, not the `(character, count)` pairs.

Example output:

    ['a', 'b', 'c']

Instead we want:

    [('a', 3), ('b', 2)]

------------------------------------------------------------------------

### Correct Implementation

``` python
def char_freq(text: str):
    freq = {}

    for char in text:
        freq[char] = freq.get(char, 0) + 1

    sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)

    return sorted_freq
```

### Example

``` python
char_freq("banana")
```

Output:

    [('a', 3), ('n', 2), ('b', 1)]

------------------------------------------------------------------------

# Key Interview Takeaways

This question tests:

-   Hash table fundamentals
-   Dictionary time complexity
-   Anagram grouping pattern
-   Debugging dictionary code
