'''Q6. Create a Student Report System: (3 Marks)
• Create 'report.txt' with 5 students and marks:
Rahul-85, Priya-90, Rohan-78, Sneha-92, Amit-65
• Read file and print only students with marks > 80
• Handle FileNotFoundError with finally block.'''

try:
	with open("report.txt", "w") as report:
		report.write("Rahul - 85\n")
		report.write("Priya - 90\n")
		report.write("Rohan - 78\n")
		report.write("Sneha - 92\n")
		report.write("Amit - 65\n")

	with open("report.txt", "r") as report:
		for line in report:
			name, marks = line.strip().split(" - ")
			if int(marks) > 80:
				print(f"{name} - {marks}")
except FileNotFoundError:
	print("File not found")
finally:
	print("Process completed")