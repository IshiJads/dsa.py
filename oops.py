class Student:
    def __init__(self,name,grade,school):
        self.name=name
        self.grade=grade
        self.school = school
    def Show_Details(self):
        return f"I am {self.name} from {self.school} in the {self.grade} grade."
object1 = Student("Ishita","8th", "AICS")
object2 = Student("Ashvin","3rd","AICS")
print (object2.Show_Details())