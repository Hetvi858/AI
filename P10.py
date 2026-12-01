
print("STUDENT PERFORMANCE EVALUATION SYSTEM")

# Take student details
name = input("Enter Student Name: ")
marks = float(input("Enter Student Marks: "))

# Rule-based system
if marks < 0 or marks > 100:
    print("Invalid Marks! Enter marks between 0 and 100.")

elif marks >= 90:
    print("Student Name:", name)
    print("Grade: A")
    print("Performance: Excellent")

elif marks >= 75:
    print("Student Name:", name)
    print("Grade: B")
    print("Performance: Very Good")

elif marks >= 60:
    print("Student Name:", name)
    print("Grade: C")
    print("Performance: Good")

elif marks >= 35:
    print("Student Name:", name)
    print("Grade: D")
    print("Performance: Pass")

else:
    print("Student Name:", name)
    print("Grade: F")
    print("Performance: Fail")
