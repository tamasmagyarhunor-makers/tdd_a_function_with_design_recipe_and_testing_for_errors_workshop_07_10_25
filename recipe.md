# {{PROBLEM}} Function Design Recipe

Copy this into a `recipe.md` in your project and fill it out.

## 1. Describe the Problem

_Put or write the user story here. Add any clarifying notes you might have._
```
As a User
So that I have an organised list of names
I want to be able to sort a list of names alphabetically.
```

## 2. Design the Function Signature

_Include the name of the function, its parameters, return value, and side effects._

```python
# EXAMPLE

def sort_names(list_of_names):
    """Sorts names of the list, alphabetically

    Parameters: (list all parameters and their types)
        list_of_names: a list of strings representing names (e.g. ["Miguel", "Anamarie"])

    Returns: (state the return value and its type)
        a list of strings in alphabetical order, each representing a name (e.g. ["Anamarie", "Miguel"])

    Side effects: (state any side effects)
        This function doesn't print anything or have any other side-effects
    """
    pass # Test-driving means _not_ writing any code here yet.
```

## 3. Create Examples as Tests

_Make a list of examples of what the function will take and return._

```python
# EXAMPLE

"""
Given a list of random names
It returns a list with the names in alphabetical order
"""
sort_names(["Rajesh", "Maria", "Devon", "Aisha", "Kenji"]) => ["Aisha", "Devon", "Kenji", "Maria", "Rajesh"]


"""
Given a empty list
It throws an error
"""
sort_names([]) throws an error saying "Don't have names to sort!"
```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
# EXAMPLE

from lib.sort_names import sort_names

"""
Given a list of random names
It returns a list with the names in alphabetical order
"""
def test_sort_names():
actual = sort_names(["Rajesh", "Maria", "Devon", "Aisha", "Kenji"])

expected = ["Aisha", "Devon", "Kenji", "Maria", "Rajesh"]

assert actual == expected

"""
Given a list of random names
It returns a list with the names in alphabetical order
"""
def test_sort_names():
    with pytest.raises(Exception) as e:
        sort_names([])
    
    actual = str(e.value)

    expected = "Don't have names to sort!"

    assert actual == expected

```

Ensure all test function names are unique, otherwise pytest will ignore them!
