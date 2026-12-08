class Student:
    school = "Sunrise School"
    def introduction(self):
        """A mtheod : a function inisde the class . self is the object it is called on."""
        return "Hi , I am a Student at " + self.school

    def details(self):
        return  f"My name is {self.name} and I study in grade {self.grade}."

anna = Student()
anna.name = input("student name ?")
anna.grade = int(input("Grade :"))
print(anna.introduction())
print(anna.details())
print(Student.details(anna))



ryan = Student()
ryan.name = "Ryan"
ryan.grade = 9
print(ryan.introduction())
print(ryan.details())