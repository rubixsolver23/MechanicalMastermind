#YO ES EL FILE DE ROBOT


listofguesses = []

class Code():
    
    def __init__(self, code, result):
        self.code = code
        self.result = result

def OneWhite(code, previous):
    #this will remove all options that do not contain at least one of the previous answer's colors
    if (previous.code[0] in code) or (previous.code[1] in code) or (previous.code[2] in code) or (previous.code[3] in code):
        pass
    else:
        return False

    totalsharedcolors = 0
    for i in range(4):
        
        
        #this line will remove all options that share the same color in the same position as the previous answer
        if code[i] == previous.code[i]:
            return False
        
        #DEBUG NOTE: THIS MAY CAUSE PROBLEMS!!!!!!!!!
        #we need to remove options that share more than 1 DIFFERENT color with the previous answer
        if previous.code[i] in code:
            #appends only if the color in previous code is found in code
            totalsharedcolors.append(i)
    
    #checks if the answer shares more than 1 color with the previous answer.
    if len(totalsharedcolors) > 1:
        return False

        
    
    

    #if it passes every check
    return True

def TwoWhite(code, previous):
    pass

def main():
    previouslyenteredcode = Code(["1", "2", "4", "6"], {"R":0, "W":1})
    guess = ["2", "5", "5", "5"]

    print(OneWhite(guess, previouslyenteredcode))

main()
