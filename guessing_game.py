import random

def guessing_game():
    number = random.randint(1, 100)
    attempts = 0
    print('Willkommen zum Zahlenratespiel! Ich habe eine Zahl zwischen 1 und 100 gewählt.')
    
    while True:
        try:
            guess = int(input('Dein Tipp: '))
            attempts += 1
            
            if guess < number:
                print('Zu niedrig!')
            elif guess > number:
                print('Zu hoch!')
            else:
                print(f'Richtig! Du hast {attempts} Versuche gebraucht.')
                break
        except ValueError:
            print('Bitte gib eine gültige Zahl ein.')

if __name__ == "__main__":
    guessing_game()