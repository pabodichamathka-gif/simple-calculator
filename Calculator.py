answer=input ("Are you a student ")
if answer =="yes":
    result=True
else:
    result=False
student_name=input("enter name")
student_age=int(input("enter age"))
ict_marks=int(input("enter ict mark"))
science_marks=int(input("enter science mark"))
maths_marks=int(input("enter maths marks"))
total_marks=ict_marks+science_marks+maths_marks
avg_marks=round(total_marks/3,2)
if avg_marks >= 75:
     grade = "A"
elif avg_marks >= 65:
     grade = "B"
elif avg_marks>=50:
     grade= "C"
elif avg_marks>=35:
     grade= "S"
else:
     grade = "F"

print("total_marks:",total_marks)
print("avg_marks:",avg_marks)
print("student_name:",student_name)
print("student_age:",student_age)
print("result:",result )
print("grade:",grade)
