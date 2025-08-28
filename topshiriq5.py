class Quiz:

    def __init__(self, question, right):
        self.question = question
        self.right = right

    def ask_question(self):
        print(self.question)
        answer = input("Javobingizni kiriting: (A/B/C/D)").strip().upper()
        if answer == self.right:
            print("True\n")
            return True
        else:
            print("False ")
            return False


savollar = [
    Quiz("1. Python qaysi tilda yozilgan? \nA) C \nB) Java \nC) Python \nD) JavaScript", "A"),
    Quiz("2. HTML nima uchun ishlatiladi? \nA) Ma'lumotlar bazasi \nB) Veb-sahifa tuzish \nC) Grafik chizish \nD) Hisob-kitob", "B"),
    Quiz("3. CSS nimani boshqaradi? \nA) Rang va dizayn \nB) Dastur mantiqi \nC) Ma'lumotlar bazasi \nD) Server sozlamalari", "A")
]

togri_javob = 0

for i in savollar:
    if i.ask_question():
        togri_javob +=1

    print(f"Siz {len(savollar)} ta savoldan {togri_javob} tasiga to'g'ri javob berdinggiz. ")