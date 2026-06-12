'''Q10. Perform the following Dictionary operations: (2 Marks)
• Create a dictionary of 3 students: {'name': ..., 'age': ..., 'marks': ...}
• Add a new student and update marks of an existing student
• Delete a student using del and check if a key exists using 'in'
• Loop through the dictionary and print all keys, values, and items
• Convert all student names to a list using dict.keys()'''

students = {
	"Rahul": {"age": 20, "marks": 90},
	"Priya": {"age": 21, "marks": 88},
	"Rohan": {"age": 19, "marks": 75}
}

students["Amit"] = {"age": 22, "marks": 81}
students["Priya"]["marks"] = 95

if "Rohan" in students:
	del students["Rohan"]

print("Keys:")
for key in students.keys():
	print(key)

print("Values:")
for value in students.values():
	print(value)

print("Items:")
for item in students.items():
	print(item)

student_names = list(students.keys())
print("Student names list:", student_names)