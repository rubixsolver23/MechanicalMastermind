#YO ES EL FILE DE ROBOT


listofguesses = []

class Code():
    
    def __init__(self, code, result):
        self.code = code
        self.result = result

def desiredMatches(code, previous, desired):
    matches = 0
    for i in range(4):
        if code[i] == previous.code[i]:
            matches += 1

    return matches == desired

def desiredSharedColors(code, previous, desired):
    sharedcolors = 0
    codeCopy = code.copy()
    previousCopy = previous.code.copy()
    for i in range(4):
        currentColor = previousCopy[i]
        if codeCopy[i] == currentColor:
            codeCopy[i] = 0
    for i in range(4):
        if currentColor in codeCopy:
            if currentColor != codeCopy[i]:
                sharedcolors += 1
                codeCopy[codeCopy.index(currentColor)] = 0

    return sharedcolors == desired

def OneWhite(code, previous):
    #this will remove all options that do not contain at least one of the previous answer's colors
    if (previous.code[0] in code) or (previous.code[1] in code) or (previous.code[2] in code) or (previous.code[3] in code):
        pass
    else:
        return False

    totalsharedcolors = []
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
    

    #remove all that have matches (same color in same spot)

    #remove all that share more than 2 colors
    totalsharedcolors = []
    for i in range(4):
    
        if previous.code[i] in code:
            #appends only if the color in previous code is found in code
            totalsharedcolors.append(i)

    #remove all that don't share at least 2 colors
    if len(totalsharedcolors) < 2:
        return False
    #checks if the answer shares more than 1 color with the previous answer.
    if len(totalsharedcolors) > 2:
        return False

def OneRed(code, previous):
    # removes all options that do not contain the previous answer's red color in the same position
    # first, check each slot to find how many matches there are
    if not desiredMatches(code, previous, 1):
        return False
    
    if not desiredSharedColors(code, previous, 0):
        return False
    
    # only if all previous checks have passed
    return True
    


def main():
    previouslyenteredcode = Code(["1", "2", "4", "6"], {"R":0, "W":1})
    guess = ["2", "5", "5", "5"]

    print(OneWhite(guess, previouslyenteredcode))

main()
