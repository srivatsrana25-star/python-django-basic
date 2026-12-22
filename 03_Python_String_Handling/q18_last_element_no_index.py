# 18. Access the last element of a list without using index number.

items = ["apple", "banana", "cherry", "date", "elderberry"]

# Using iterable unpacking (no index used)
*_, last_element = items

# Alternative: next(reversed(items))
print("List:", items)
print("Last element:", last_element)
