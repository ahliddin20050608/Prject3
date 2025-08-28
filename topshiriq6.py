from random import choice
class TicTacToe:
    

    def __init__(self, user1, user2):
        self.user1 = user1
        self.user2 = user2
        self.menu = [" " for i in range(9)]
        self.mark = "X"


    def reset(self):
        self.menu = [" "for _ in range(9)]
        self.mark = "X"

        
    def show(self):
        print("\n    TIC TAC TOE")
        print(f"   {self.user1} (X) vs {self.user2} (O)\n")
        print("  -------------")
        for i in range(len(self.menu)):
            if i % 3 == 0 and i != 0:
                print("\n  ---+---+---")
            print(f"  {self.menu[i]}", end="")
            if i % 3 != 2:
                print(" |", end="")
        print("\n  -------------\n")

    def start(self):
        while True:
            self.show()

            while True:
                number = int(input(f"{self.mark} tanlang (1-9): "))
                if 1 <= number <= 9 and self.menu[number - 1] == " ":
                    self.menu[number - 1] = self.mark
                    break
                else:
                    print("Noto'g'ri tanlov! Bo'sh joydan tanlang.")


            data = self.check()
            if data:
                if data == "Draw":
                    print("Draw")
                elif data == "X":
                    print(f"{self.user1} yutdi.")
                else:
                    print(f"{self.user2} yutdi. ")
                break
            if self.mark == "X":
                self.mark = "O"
            else:
                self.mark = "X"


    def check(self):
        if self.menu[0] == self.menu[1] and self.menu[0] == self.menu[2] and self.menu[0] != " ":
            return self.menu[0]
        elif self.menu[0] == self.menu[4] and self.menu[0] == self.menu[8] and self.menu[0] != " ":
            return self.menu[0]
        elif self.menu[0] == self.menu[3] and self.menu[0] == self.menu[6] and self.menu[0] != " ":
            return self.menu[0]
        elif self.menu[1] == self.menu[4] and self.menu[1] == self.menu[7] and self.menu[1] != " ":
            return self.menu[1]
        elif self.menu[2] == self.menu[4] and self.menu[2] == self.menu[6] and self.menu[2] != " ":
            return self.menu[2]
        elif self.menu[2] == self.menu[5] and self.menu[2] == self.menu[8] and self.menu[2] != " ":
            return self.menu[2]
        elif self.menu[3] == self.menu[4] and self.menu[3] == self.menu[5] and self.menu[3] != " ":
            return self.menu[3]
        elif self.menu[6] == self.menu[7] and self.menu[6] == self.menu[8] and self.menu[6] != " ":
            return self.menu[6]
        elif " " not in self.menu:
            return "Draw"
        else:
            return None

        
name1 = input("Birinchi o`yinchi ismi: ")
name2 = input("Ikkinchi o`yinchi ismi: ")
game = TicTacToe(name1,name2)

while True:
    game.start()

    mind = input("Yana o`ynaysizmi? (yes/no):  ").strip().lower()
    if mind != "yes":
        print("O'yin tugadi. Rahmat!")
        break
    game.reset()
    