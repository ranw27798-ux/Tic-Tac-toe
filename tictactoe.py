import random 
def tic_tac_toe():
    instruction = input("Do you need instructions: yes/no")
    if instruction == "yes":
        language = input("Choose a language:english for english ，输入中文来获得中文")
        instructions(language)
    while True:
        character = input("x for x in the game , o for o")
        main("x" if character == "x" else "o")
        print("Thank you for playing tic tac toe v2.0!")
        choice = int(input("0 for exit , 1 for continue， 2 for update log"))
        if choice == 0:
            break
        elif choice == 1:
            continue 
        elif choice == 2:
            instructions("log")
def main(character:str):
    matrix = [["","",""],["","",""],["","",""]]
    print_game(matrix, character)
    choice = input("choose a game mode: easy,medium or hard")
    print(f"put in the coordinate you want to put your {character}, ex: 1,1 for the top left corner")
    while True:
        try:
            coordinate = input("coordinate: ").split(",")
            if matrix[int(coordinate[0])-1][int(coordinate[1])-1] == "":
                matrix[int(coordinate[0])-1][int(coordinate[1])-1] = True
            else:
                print("you enter a wrong coordinate")
                continue
        except IndexError:
            print("you enter a wrong coordinate")
            continue
        print_game(matrix,character)
        if status(matrix) == "win":
            print("You win!")
            break
        elif status(matrix) == "tie":
            print("It's a tie!")
            break 
        decision = enemy_decision(matrix, choice)
        matrix[decision[0]-1][decision[1]-1] = False
        print_game(matrix, character)
        if status(matrix) == "lose":
            print("You lose!")
            break
        elif status(matrix) == "tie":
            print("It's a tie!")
            break 
def enemy_decision(matrix:list, difficulty:str):
    if difficulty == "easy":
        while True:
            test = [random.randint(1, 3), random.randint(1, 3)]
            if matrix[test[0]-1][test[1]-1] == "":
                break
        return test 
    elif difficulty == "medium":
        if core(matrix, "medium") != None:
            return core(matrix, "medium")
        else:
            while True:
                test = [random.randint(1, 3), random.randint(1, 3)]
                if matrix[test[0]-1][test[1]-1] == "":
                    break
            return test
    elif difficulty == "hard":
        if core(matrix, "hard") != None:
            return core(matrix, "hard")
        else:
            # try to win if there's no problem with the player
            # we should detect the center with the highest mathmatical value first
            if matrix[1][1] == "":
                return [2, 2]
            # next up detect the corner if the center is taken 
            if "" in [matrix[0][0], matrix[0][2], matrix[2][0], matrix[2][2]] and matrix[1][1] == True:
                if matrix[0][0] == "":
                    return [1, 1]
                elif matrix[0][2] == "":
                    return [1, 3]
                elif matrix[2][0] == "":
                    return [3, 1]
                elif matrix[2][2] == "":
                    return [3, 3]
            # at last try to get these 
            for index, i in enumerate(matrix):
                if True not in i:
                    return [index + 1, random.randint(1, 3)]
            for i in range(0, 3):
                if True not in [matrix[0][i], matrix[1][i], matrix[2][i]]:
                    return [random.randint(1, 3), i + 1]
            x1 = [matrix[0][0], matrix[1][1], matrix[2][2]]
            if True not in x1:
                if x1[0] == "":
                    return [1, 1]
                elif x1[1] == "":
                    return [2, 2]
                elif x1[2] == "":
                    return [3, 3]
            x2 = [matrix[0][2], matrix[1][1], matrix[2][0]]
            if True not in x2:
                if x2[0] == "":
                    return [1, 3]
                elif x2[1] == "":
                    return [2, 2]
                elif x2[2] == "":
                    return [3, 1]
            # if everything fails ,try random
            while True:
                test = [random.randint(1, 3), random.randint(1, 3)]
                if matrix[test[0]-1][test[1]-1] == "":
                    break
            return test 
def core(matrix:list, dif:str):
    x1 = [matrix[0][0], matrix[1][1], matrix[2][2]]
    x2 = [matrix[0][2], matrix[1][1], matrix[2][0]]
    # if it is close to win ,then nothing matters
    if dif == "hard":
        for index, i in enumerate(matrix):
            if i.count(False) == 2 and True not in i:
                return [index+1, (i.index("")+1)]
        for i in range(0, 3):
                if [matrix[0][i], matrix[1][i], matrix[2][i]].count(False) == 2 and True not in [matrix[0][i], matrix[1][i], matrix[2][i]]:
                    return [[matrix[0][i], matrix[1][i], matrix[2][i]].index("")+1, i + 1]
        if x1.count(False) == 2:
                if x1[0] == "":
                    return [1, 1]
                elif x1[1] == "":
                    return [2, 2]
                elif x1[2] == "":
                    return [3, 3]
        if x2.count(False) == 2:
                if x2[0] == "":
                    return [1, 3]
                elif x2[1] == "":
                    return [2, 2]
                elif x2[2] == "":
                    return [3, 1]
    # detect player's close win
    for index, i in enumerate(matrix):
        if i.count(True) == 2 and False not in i:
            return [index+1, (i.index("")+1)]
    for i in range(0, 3):
        if [matrix[0][i], matrix[1][i], matrix[2][i]].count(True) == 2 and False not in [matrix[0][i], matrix[1][i], matrix[2][i]]:
            return [[matrix[0][i], matrix[1][i], matrix[2][i]].index("")+1, i + 1]
    if x1.count(True) == 2:
        if x1[0] == "":
            return [1, 1]
        elif x1[1] == "":
            return [2, 2]
        elif x1[2] == "":
            return [3, 3]
    if x2.count(True) == 2:
        if x2[0] == "":
            return [1, 3]
        elif x2[1] == "":
            return [2, 2]
        elif x2[2] == "":
            return [3, 1]
def status(matrix:list):
    for i in matrix:
        if i == [True, True, True]:
            return "win"
        elif i == [False, False, False]:
            return "lose"
    for i in range(0, 3):
        if matrix[0][i] == matrix[1][i] == matrix[2][i]:
            if matrix[0][i] == True:
                return "win"
            elif matrix[0][i] == False:
                return "lose"
    if matrix[0][0] == matrix[1][1] == matrix[2][2]:
        if matrix[0][0] == True:
            return "win"
        elif matrix[0][0] == False:
            return "lose"
    if matrix[0][2] == matrix[1][1] == matrix[2][0]:
        if matrix[0][2] == True:
            return "win"
        elif matrix[0][2] == False:
            return "lose"
    if "" not in matrix[0] and "" not in matrix[1] and "" not in matrix[2]:
        return "tie"
def print_game(matrix: list, character:str):
    if character == "x":
        enemy = "o"
    else:
        enemy = "x"
    sentence = ""
    for i in matrix:
                for j in i:
                    if j == "":
                        sentence += "+ "
                    elif j == True:
                        sentence += f"{character} "
                    elif j == False:
                        sentence += f"{enemy} "
                sentence += "\n"
    print(sentence)
def instructions(language:str):
    with open("/Users/ranwang/tic tact toe instructions", "r") as text:
        if language == "english":
            text.seek(0)
        elif language == "中文":
            text.seek(518)
        elif language == "log":
            text.seek(1000)
        for i in text:
            i = i.strip()
            if "井" in i and language == "english":
                break
            if "@" in i and language == "中文":
                break
            print(i)
tic_tac_toe()