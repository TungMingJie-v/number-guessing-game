import random
def game() :
    lower = int(input('enter a number for the lower bound: '))
    higher = int(input('enter a number for the higher bound: '))
    print('You have 7 tries')
    correct_number = random.randint(lower,higher)
    count = 0
    print(correct_number)
    for tries in range(7):
        count+=1
        guess = int(input('Enter your guess: '))
        if guess == correct_number:
            print(f'congratulations! you did it in {count} try')
            break
        elif guess > correct_number:
            print('you guessed too high')
        else:
            print('you guessed too low')
    if count == 7:
        print(f'sorry! the correct number is {correct_number}')
game()