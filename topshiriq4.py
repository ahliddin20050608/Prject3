class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    def ortacha_baho(self, student):
        middle = sum(student.baholar)/len(student.baholar)
        print(f"{student.name}ning o'rtacha bahosi: {middle}")

class Student:
    def __init__(self, name, baholar):
        self.baholar = baholar
        self.name = name
    def __str__(self):
        return f"Student: {self.name}, Baholar: {self.baholar}"
    
a = Teacher("Ali", "Dasturlash asoslari")
b = Student("Ali", [4, 5, 4, 3])

a.ortacha_baho(b)
