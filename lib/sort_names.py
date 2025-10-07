from lib.empty_name_list_exception import EmptyNameListException

def sort_names(list_of_names):
    if list_of_names == []:
        raise EmptyNameListException("Don't have names to sort!")

    return sorted(list_of_names)