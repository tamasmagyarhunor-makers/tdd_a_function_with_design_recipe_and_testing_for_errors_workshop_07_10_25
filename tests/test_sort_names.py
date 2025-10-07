from lib.sort_names import sort_names
from lib.empty_name_list_exception import EmptyNameListException
import pytest

"""
Given an empty list of random names
It returns a list with the names in alphabetical order
"""
def test_sort_names():
    actual = sort_names(["Rajesh", "Maria", "Devon", "Aisha", "Kenji"])

    expected = ["Aisha", "Devon", "Kenji", "Maria", "Rajesh"]

    assert actual == expected

"""
Given an empty list
It throws an error saying "Don't have names to sort!"
"""
def test_sort_names_throws_error_for_empty_list():
    with pytest.raises(EmptyNameListException) as error:
        sort_names([])
    print(error)
    print(error.value)
    actual = str(error.value)

    expected = "Don't have names to sort!"

    assert actual == expected


# def test_sort_names_throws_error_for_x():
#     with pytest.raises(ListHasNonStringValueException) as e:
#         sort_names(["Daniel", True, 2])
    
#     actual = str(e.value)

#     expected = "Don't have names to sort!"

#     assert actual == expected
