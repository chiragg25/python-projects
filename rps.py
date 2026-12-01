import random as rand
choices = ['rock', 'paper', 'scissors']
userscore: int = 0
botscore: int = 0
while True:
    print('1.rock\n2.paper\n3.scissors\n4.exit')
    userin: int = int(input('Enter your choice: '))
    botin: str = rand.choice(choices)
    if (userin == 1 and botin == 'rock') or (userin == 2 and botin == 'paper') or (userin == 3 and botin == 'scissors'):
        print(f'User: {choices[userin-1]}')
        print(f'Bot: {botin}')
        print('Draw!')
    elif (userin == 1 and botin == 'scissors') or (userin == 2 and botin == 'rock') or (userin == 3 and botin == 'paper'):
        print(f'User: {choices[userin-1]}')
        print(f'Bot: {botin}')
        print('User wins!')
        userscore+=1
    elif (userin == 1 and botin == 'paper') or (userin == 2 and botin == 'scissors') or (userin == 3 and botin == 'rock'):
        print(f'User: {choices[userin-1]}')
        print(f'Bot: {botin}')
        print('Bot wins!')
        botscore+=1
    elif userin == 4:
        print('Exiting the game...')
        break
    else:
        print('Invalid choice')
    print('\n')


if userscore > botscore:
    print(f'User wins the game with the score of {userscore} to {botscore}!')
elif botscore > userscore:
    print(f'Bot wins the game with the score of {botscore} to {userscore}!')
else:
    print(f'It\'s a draw!')

