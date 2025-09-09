class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
    def display(self):
        print(f"Name: {self.name},Roll No:{self.roll_no},Marks:{self.marks}")
s1=Student("Alice",1,85)
s2=Student("Bob",2,90)
s1.display()
s2.display()
