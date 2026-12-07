class Student:
    # class attribute
    institute = "KodNest" 
    # instance attributes
    def __init__ (self,name,marks):
        self.name = name
        self.marks = marks
    
    def display(self):
        print(f"Name: {self.name}")
        print(f"Marks: {self.marks}")
        print(f"Institute: {self.institute}")

    def study(self, course):
        print(f"{self.name} the student studie {course}s")

    @staticmethod
    def trip(student):
        print(f"{student.name} goes for a trip")
    
    @classmethod
    def change_institute(cls, new_institute):
        cls.institute = new_institute

s1 = Student("Bhumika", 90)
s2 = Student("Sunitha", 88)

s1.display()
s2.display()
s1.study("Python")
s2.study("AI")
Student.trip(s2)

    
