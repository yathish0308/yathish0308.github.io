
student = ("Ravi", 20, "CSE", 8.5)

print("Student Details:", student)

print("Name:", student[0])
print("Last Element:", student[-1])

name, age, branch, cgpa = student

print("Name:", name)
print("Age:", age)
print("Branch:", branch)
print("CGPA:", cgpa)

numbers = (10, 20, 30, 20, 40)
print("Count of 20:", numbers.count(20))

print("Index of 30:", numbers.index(30))

a = (1, 2)
b = (3, 4)

print("Combined Tuple:", a + b)

print("Repeated Tuple:", a * 2)

try:
    student[0] = "Priya"
except TypeError:
    print("Tuple cannot be modified")
