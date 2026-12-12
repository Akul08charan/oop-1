class student:
    print("Python read the student blueprint")
    school="sunrise school"
    grade=10
    print("Class variable grade:",grade)

anna =  student()
ryan = student()
print("anna is a ", type(anna))

print(" anna's school: ",anna.school,"ryan's grade:",ryan.grade)
new_grade = int(input(" New class grade?"))
student.grade = new_grade
print("after changing the class grade: anna", anna.grade,"ryan",ryan.grade)

anna.grade=12
print("anna",anna.grade,"ryan",ryan.grade,"student",student.grade)

