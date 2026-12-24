#Write a Python program to take a student's name as input and store it in a text file.
name = input("Enter student name: ")
file = open("student.txt", "w")
file.write(name)
file.close()
print("Data stored successfully")

#Write a Python program to read and display the content of a text file.
file = open("student.txt", "r")
data = file.read()
print(data)
file.close()

#Write a Python program to read and display each line from a text file using a loop.
file = open("students.txt", "r")
for line in file:
    print(line.strip())
file.close()

#Write a python program to take another student's as input and add it to an existing file without deleting the previous data.
name = input("Enter student name: ")
file = open("student.txt", "a")
file.write("\n" + name)
file.close()
print("Data added successfully")