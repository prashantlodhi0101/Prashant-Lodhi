'''Q8. Perform the following List operations: (2 Marks)
• Create a list of 5 student names
• Add 2 more names using append() and insert()
• Remove a name using remove() and delete by index using pop()
• Sort the list alphabetically and print it in reverse order
• Slice the list to print only the first 3 elements'''

list = ["amit","sunil","ram","raju","aryan"]

list.append("Suraj")
list.append("Anish")
list.remove("ram")
list.pop(2)
print(list)
sa = list.sort()
print(list[:3])