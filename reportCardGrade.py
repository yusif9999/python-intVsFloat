# Report Card Grade Application

# To do : See the difference between int() and round()

examGrade1 = 70
examGrade2 = 85
examGrade3 = 90
examGradeTotal = examGrade1 + examGrade2 + examGrade3
examGradeAverage = examGradeTotal / 3

print(examGradeTotal)
print("Exam Grade Average (Unrounded):",round(examGradeAverage,2))
print("Exam Grade Average:",int(examGradeAverage))
print("Exam Grade Average (Rounded):",round(examGradeAverage))

# Question : Why did the same average give two different whole numbers? If you were the student, which one would you want?

# My answer : Because a division operation is used here, and because division in the Python programming language always gives results with a decimal part, I first converted that average from the float type to the int type. Because in the Python programming language, when you divide two int numbers that divide each other evenly, the result is of the float type --> For example : 8 / 4 = 2.0 | In the other case, since this number comes out as 81.666666..., if I round it with round without converting it to int, it is automatically converted to the int type anyway. So I get the result 82, and if I were the student, I would choose the rounded grade. The reason is not just that the grade is 1 point higher, but that the grade I got is 81.66666 ! So the number 81.66 is closer to 82, and in my opinion nothing would stand in the way of me choosing the rounded value