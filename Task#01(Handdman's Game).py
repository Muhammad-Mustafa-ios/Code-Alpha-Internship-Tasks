import random
import os
import time
def color_print(text, color):
    print(color + text + Style.RESET_ALL)
from colorama import Fore, Style, init

init(autoreset=True)

def slow_print(text, delay=0.05):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def Sigle_player(single_words,computer,player):
    os.system("cls")
    print("============ Haggman's Game ===========\n")
    print("============ Sigle Player ===========\n")
    slow_print("Computer is Searching a word ####################\n")

    random_word=random.choice(single_words).upper()
    
    chance=len(random_word)+3
    guess_space=[]
    print("Word:",end=" ")
    for x in range(len(random_word)):
        guess_space.append('-')
        print(guess_space[x],end=" ")
    print(end="           ")

    
    while(chance!=0):
         guess=input("Guess the letter: ")
         guess=guess.upper()
        
         if guess in random_word:
            print("Great guess.....!",end="               ")
            print(f"(Chances Left:{chance})\n")
            for x in range(len(random_word)):
                if random_word[x]==guess:
                    guess_space[x]=guess
            print("Word:",end=" ")

            for x in range(len(random_word)):
              print(guess_space[x],end=" ")

            if "".join(guess_space)==random_word:
             slow_print("\nCongratulation You Win The Match .............!\n")
             player=player+10
             return computer,player
            else:
            
             print(end="           ")
            
         else:
            chance=chance-1
            print("Wrong Guess....Try Again",end="      ")
           
            print(f"(Chances Left:{chance})\n")
            print("Word:",end=" ")
            for x in range(len(random_word)):
             guess_space.append('-')
             print(guess_space[x],end=" ")
            print(end="           ")
    else:
        slow_print("\nBest of Luck For The Next Time ..............!\n")
        computer=computer+10
        return computer,player




def Multi_player(player_1,player_2):
   
    print("============ Multi Player ===========\n")
    slow_print("Loading Please Wait ####################\n\n")
    slow_print("Loading Player 01 #########################\n")
    word=input("Enter your Word Player 01: ").upper()
    
    chance=len(word)+3
    guess_space=[]
    slow_print("\n\nLoading Player 02 #########################\n")
    print("Word:",end=" ")
    for x in range(len(word)):
        guess_space.append('-')
        print(guess_space[x],end=" ")
    print(end="           ")

    
    while(chance!=0):
         guess=input("Guess the letter Player 02: ")
         guess=guess.upper()
        
         if guess in word:
            print("Great guess Player 02.....!",end="               ")
            print(f"(Chances Left:{chance})\n")
            for x in range(len(word)):
                if word[x]==guess:
                    guess_space[x]=guess
            print("Word:",end=" ")

            for x in range(len(word)):
              print(guess_space[x],end=" ")

            if "".join(guess_space)==word:
             slow_print("\nCongratulation ""Player 02"" You Win The Match .............!\n")
             player_2=player_2+10
             return player_1,player_2
            else:
            
             print(end="           ")
            
         else:
            chance=chance-1
            print("Wrong Guess Player 02....Try Again",end="      ")
            print(f"(Chances Left:{chance})\n")
            print("Word:",end=" ")
            for x in range(len(word)):
             guess_space.append('-')
             print(guess_space[x],end=" ")
            print(end="           ")
    else:
        slow_print("\nGreat Word ""Player 01"",You Win The Match ..............!\n")
        player_1=player_1+10
        return player_1,player_2

        
                
def score_board(player_1,player_2):
    print("\n============ Score Board ==============\n")
    print(f"Player 1 score---->{player_1}points")
    print(f"Player 2 score---->{player_2}points\n")
    if player_1>player_2:
        print("Winner:Player 1\n")
    elif player_2>player_1:
       print("Winner:Player 2\n")


def New_game(player_1,player_2):
    os.system("cls")
    print("============ Haggman's Game ===========\n")
    player_1=0
    player_2=0
    return player_1,player_2


    

            
            












#main body
player_1=0
player_2=0
single_words=["Pakistan","Iqbal"]

while True:
 
 print("============ Haggman's Game ===========\n")
 slow_print("Loading Please Wait ####################\n\n")
 print("1:New Game")
 print("2:Sigle Player")
 print("3:Multiplayer Player")
 print("4:View Score Board")
 print("5:Exit Game")
 get_option=input("Option: ")
 os.system("cls")
 match get_option:

    case '1':
        player_1,player_2=New_game(player_1,player_2)
        slow_print("New Game Loading #################################\n")
        continue
       
    case '2':
        player_1,player_2=Sigle_player(single_words,player_1,player_2)

    case '3':
        player_1,player_2=Multi_player(player_1,player_2)
    case '4':
        score_board(player_1,player_2)
    case '5':
        score_board(player_1,player_2)
        slow_print("\nThanks for playing game,Good Bye ...........!\n")
        break
    case _:
        slow_print("Invalid Option,Try Again .......")
        
        