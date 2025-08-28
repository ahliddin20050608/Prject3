class Student:

    def __init__(self, name:str, age:int, baholar:list):
        self.name = name 
        self.age = age
        self.baholar = baholar


    def __gt__(self, other):
        if isinstance(other, Student):
            return self.age > other.age
               
    def ortacha_baho(self):
        return sum(self.baholar) / len(self.baholar)
             
    def yuqori_baho(self, other):
        return self.ortacha_baho() > other.ortacha_baho()
    
a = Student("Ali", 16, [5,4,5,3,4])
b = Student("Vali", 16,[5,3,4,3,5])

if a > b:
    print(f"Yoshi katta student:  {a.name}, Yosh{a.age}")
elif b>a:
    print(f"Yoshi katta : {b.name} Yoshi: {b.age}")
else:
    print("Ikki studentning yoshi teng.")

if a.yuqori_baho(b):
    print(f"Eng a`lochi: {a.name}, o'rtacha baho: {a.ortacha_baho()}")
elif b.yuqori_baho(a):
    print(f"Eng a`lochi: {b.name}, o'rtacha baho: {b.ortacha_baho()}")
else:
    print("O'rtacha baholari teng.")
