class Student:
    name = "Vikas"
    age = 22
    cgpa = 7.13

    def  study(self):
        #print("Vikas studies")
        print(self.name + " studies")

    def project(self):
        #print("Vikas does project")
        print(self.name + " does project")

sv = Student()
print(sv.name)
print(sv.age)
print(sv.cgpa)
sv.study()
sv.project()

# for mentor
class Mentor:
    name = "Gamana"
    age = 29
    skill = ["Python", "Java"]

    def teach(self):
        print(self.name + " teach")

    def grooms(self):
        print(self.name + " grroms")

    def project(self):
        print(self.name + " projects")

m = Mentor()
print(m.name)
print(m.age)
print(m.skill)
m.teach()
m.grooms()
m.project()