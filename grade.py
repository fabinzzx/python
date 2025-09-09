score=int(input("Enter the student's score:"))
if score>=90:
    grade="Excellent"
elif score>=75:
    grade="Very Good"
elif score>50:
    grade="Average"
else:
    grade="Fail" 
print("Student's grade is",grade)