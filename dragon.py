#This is the dragon realm the guess game
import random
import time

def game_intro():
    print('''You are in a land full of dragons. In front of you,
             you see two caves. In one cave, the dragon is friendly
             and will share his treasure with you. The other dragon
             is greedy and hungry, and will eat you on sight.''')
    print()
    
def choose_cave():
    cave = ''
    while cave != '1' and cave != '2':
        print('Which cave will you go into? (1 or 2)')
        cave = input()
    return cave

def check_cave(chosen_cave):
    print('You aproach the cave....')
    time.sleep(2)
    print('It is dark and spooky....')
    time.sleep(2)
    print('A large dragon jumps out in front of you! He opens his jaws and....')
    time.sleep(2)
    friendly_cave = random.randint(1,2)
    if chosen_cave == str(friendly_cave):
        print('Give you his treasure!')
    else:
        print('Gobbles you down in one bite!')
        
play_again = 'yes'
while play_again == 'yes' or play_again == 'y':
    game_intro()
    cave_num = choose_cave()
    check_cave(cave_num)
    
    print('Do you want to play again? (yes or no)?')
    play_again = input()