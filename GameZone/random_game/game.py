import random


def generate_number():

    number = random.randint(1, 100)

    return number


def check_guess(number, guess):

    if guess > number:

        return "Too High"

    elif guess < number:

        return "Too Low"

    else:

        return "Correct"