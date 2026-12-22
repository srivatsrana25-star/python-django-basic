# 18. Reverse keys and values in a dictionary.

original = {"a": 1, "b": 2, "c": 3, "d": 4}
reversed_dict = {value: key for key, value in original.items()}

print("Original dictionary:", original)
print("Reversed dictionary:", reversed_dict)
