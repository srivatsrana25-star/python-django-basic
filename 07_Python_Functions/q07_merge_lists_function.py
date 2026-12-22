# 7. Function to merge two lists.


def merge_lists(list1: list, list2: list) -> list:
    return list1 + list2


if __name__ == "__main__":
    a = [1, 2, 3]
    b = [4, 5, 6]
    print("List 1:", a)
    print("List 2:", b)
    print("Merged:", merge_lists(a, b))
