print("Welcome to the STUDENT GRADE CALCULATOR!")
student_name =input("enter name:" )
mark1=float(input("marks in 1 subject:"))
mark2=float(input("marks in 2 subject:"))
mark3=float(input("marks in 3 subject:"))
total =mark1+mark2+mark3
percentage=total/3

print("student name: ",student_name)
print("total marks: ",total)
print("percentage: ",percentage)
