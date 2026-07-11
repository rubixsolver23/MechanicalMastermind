import bot

class Board:
    def __init__(self, holes, colors, maxGuesses):
        self.holes = holes # how many slots are in the code
        self.numberOfColors = colors # how many colors are in the code
        self.maxGuesses = maxGuesses
        self.guesses = [] # This holds each guess, given as a list of lists, where each inner list is a guess
        self.feedback = [] # This will hold the feedback for each guess, given as a list of dictionaries with keys "R" and "W"
        self.code = [] # the code to be guessed, given as a list of integers
        self.usingBot = False # This is a flag to indicate whether the bot is being used or not. If it is, then the bot will make guesses for you.
        self.bot = None # This will hold the bot object if the bot is being used.
        self.currentRound = 0 # this starts at 0, but increments by 1 at the beginning of the round() function so it lines up with the number of guesses made.

    def __repr__(self):
        '''
        This function prints it out in a fancy way, e.g.: 
        10 |    |
        9  |    |
        8  |    |
        7  |    |
        6  |    |
        5  |    |
        4  |    |
        3  |    |
        2  |    |
        1  |    |
        '''
        string = ""
        for i in range(self.maxGuesses, 0, -1):
            if i > len(self.guesses):
                if i < 10:
                    string += " "
                string += f"{i} | "
                string += " " * self.holes
                string += " | "
                string += " " * self.holes
                string += "\n"
            else:
                reds = self.feedback[i-1]["R"]
                whites = self.feedback[i-1]["W"]
                empty = self.holes - reds - whites
                if i < 10:
                    string += " "
                string += f"{i} | "
                string += "R" * reds
                string += "W" * whites
                string += " " * empty
                string += " | "
                for j in range(self.holes):
                    string += str(self.guesses[i-1][j])
                string += "\n"
        return string
    
    def createCode(self):
        '''
        This function creates a random code to be guessed. It is called at the beginning of the game.
        '''
        import random
        self.code = [random.randint(1, self.numberOfColors) for _ in range(self.holes)]
    
    def addGuess(self, guess, feedback):
        '''
        This function adds a guess and its feedback to the board.
        guess: a list of integers, e.g. [1, 2, 3, 4]
        feedback: a dictionary with keys "R" and "W", e.g. {"R": 2, "W": 1}
        '''
        self.guesses.append(guess)
        self.feedback.append(feedback)

    def gradeGuess(self, guess):
        '''
        This function grades a guess and returns the feedback.
        guess: a list of integers, e.g. [1, 2, 3, 4]
        returns: a dictionary with keys "R" and "W", e.g. {"R": 2, "W": 1}
        '''
        reds = 0
        whites = 0
        copy = guess.copy()
        code = self.code.copy()
        for i, v in enumerate(guess):
            if v == code[i]:
                reds += 1
                code[i] = 0
                copy[i] = 0
        
        for i, v in enumerate(copy):
            if v != 0 and v in code:
                whites += 1
                code[code.index(v)] = 0

        return {"R": reds, "W": whites}
    
    def promptGuess(self):
        '''
        This function prompts the user for a guess and returns it as a list of integers.
        It runs differently depending on whether the bot is being used or not. If the bot is being used, it will call the bot's guess function. If not, it will prompt the user for input.
        '''
        if self.usingBot:
            guess = self.bot.makeGuess()
            return guess
        else:
            while True:
                guess = input(f"Enter your guess ({self.holes} digits, each between 1 and {self.numberOfColors}): ")
                if len(guess) != self.holes:
                    print(f"Your guess must be {self.holes} digits long.")
                    continue
                if not all(c in "".join(str(i) for i in range(1, self.numberOfColors + 1)) for c in guess):
                    print(f"Your guess must only contain digits between 1 and {self.numberOfColors}.")
                    continue
                return [int(c) for c in guess]
        
    def round(self):
        '''
        This function runs a round of the game.
        '''
        self.currentRound += 1
        print(self)
        if self.usingBot:
            input("Enter for next round...")
        guess = self.promptGuess()
        feedback = self.gradeGuess(guess)
        self.addGuess(guess, feedback)
        if feedback["R"] == self.holes:
            return True

        if self.usingBot:
            self.bot.previousGuess = bot.Code(guess, feedback)
            self.bot.previousGuesses.append(self.bot.previousGuess)

        return False

def main():
    mainBoard = Board(5, 8, 12) # this is a board with 5 holes, 8 colors, and a maximum of 12 guesses. You can change these numbers to whatever you want.
    mainBoard.createCode() # This creates a random code to be guessed.

    mainBoard.usingBot = True # This sets the flag to indicate that the bot is being used. You can set this to False if you want to play manually.
    mainBoard.bot = bot.Bot(mainBoard.holes, mainBoard.numberOfColors) # This creates a bot object with the same number of holes and colors as the board.

    while mainBoard.currentRound < mainBoard.maxGuesses:
        if mainBoard.round(): # This runs a round of the game. You can call this function as many times as you want to play multiple rounds.
            break

    print(mainBoard)
    print("Congratulations! You guessed the code!")

if __name__ == "__main__":
    main()
