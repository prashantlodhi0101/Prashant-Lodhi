'''Q7. Create an Employee File System: (3 Marks)
• Create 'employees.txt' with 3 employees
• Read the file and print
• Append 2 more employees
• Read updated file
• Delete the file and verify using os.path.exists()'''

with open("employees.txt","w") as emp:
    emp.write("Rahul\n")
    emp.write("Amit\n")
    emp.write("Aryan\n")
    emp.close()
    print("file Created successfully")

with open("employees.txt","a") as emp:
    emp.write("Sneha\n")
    emp.write("Prashant\n")
    emp.close()
    print("File updated Successfully")

with ("employees.txt","r") as file:
    print(file.read())
