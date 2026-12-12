class student:
    school = "sunrise school"
    def introduction(self):
        return "hi, iam am a student at"+ self.school

    def details(self):
        return f"my name is{self.name}and I study in {self.grade}"

anna = student()
anna.name = input("student name?")
anna.grade = int(input("grade?"))
print(anna.introduction)
print(anna.details())
print(student.details(anna))

ryan = student()
ryan.name = "ryan"
ryan.grade = 9
print(ryan.details())

