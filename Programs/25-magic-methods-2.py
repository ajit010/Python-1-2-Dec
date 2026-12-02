

class Student:

    def __init__(self,name,marks,grade):
        self.name=name
        self.marks=marks
        self.grade=grade

    def __str__(self):
        return f"Name: {self.name}, Marks: {self.marks}, Grade: {self.grade}"
    

    def __add__(self, other):
        return self.marks + other.marks


## Creating Objects

s1 = Student("Rahul", 80, "A")
s2 = Student("Aman", 75, "B")

print(s1)
print(s2)

print(s1+s2)
