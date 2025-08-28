from random import randint

class Game:

    def __init__(self):
        self.reset_game()
    def reset_game(self):
        self.menu = randint(1, 100)
        print(self.menu)
        self.tries = 7
    def guess(self):
        number = int(input("O'ylagan soningizni kiriting: "))  
        if number < 0 or number > 100:
            print("Iltimos 1 va 100 oralig`idagi sonlardan kiriting: ") 
            return False
            

        self.tries -= 1
        print(f"Sizda {self.tries} ta urinish qoldi.")
        
        result = self.check(number)

        if result == "kichik":
            print("Topaolmadingiz.")
            print("Men o'ylagan son kichikroq")
        elif result == "katta":
            print("Topaolmadingiz.\nMen o'ylagan son kattaroq")
        else:
            print("Topdingiz malades👏👏👏")
            return True


        if self.tries == 0:
            print(f"Urinishlar soni tugadi. Men o`ylagan son {self.menu} edi.")
            return True

    def check(self, number):
        if number > self.menu:
            return "kichik"
        elif number < self.menu:
            return "katta"
        else:
            return "teng"



a = Game()
print("Men (1 - 100) oralig'ida bir so'z  o'yladim. Topaolasizmi?")

while True:
    if a.guess():
        mind = input("Yana o`ynaysizmi? (yes/no)  ").strip().lower()
        if mind == "yes":
            a.reset_game()
            print("Yangi o'yin boshlandi. Omad!")
        else:
            print("The end. Thank you!")
            break

    

