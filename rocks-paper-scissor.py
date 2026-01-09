import random

#Create a player variable and select number 1 to 3 with input()
player1 = (input('1)✊'))
player2 = (input('2)🤚'))
player3 = (input('3)✌️'))
player = int(input('Pick a number:'))
players = [player1, player2, player3]
#Use random.randint() method to assign a number to the computer variable (1 to 3).
computer = random.randint(1, 3)

#Lastly, use control flow to compare the user's choice and the computer's choice, determine the winner, and print out who won
for player in players:
    if player == player1:
        print('Rock beats Paper')
    elif player == player2:
        print('Paper beats Rock')
    elif player == player3:
            print('Scissor beats Paper')
    else:
        print('Draw')

print(f'You chose {player}')
print(f'Computer chose {computer}')
print(f'You {player} and Computer {computer}')