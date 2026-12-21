import tkinter as tk

from .game import generate_number
from .game import check_guess


def start_game_random():

    root = tk.Tk()
    root.title("Number Guessing Game")
    root.geometry("800x550")

    number = generate_number()
    attempts = 0

    title = tk.Label(root,text="NUMBER GUESSING GAME",font=("Arial", 24))
    title.pack(pady=30)

    message = tk.Label(root,text="Guess a number between 1 and 100",font=("Arial", 14))
    message.pack(pady=10)

    entry = tk.Entry(root,font=("Arial", 18),justify="center")
    entry.pack(pady=15)

    attempt_label = tk.Label(root,text="Attempts: 0",font=("Arial", 12))

    attempt_label.pack(pady=10)


    def guess_number():
        nonlocal attempts
        guess = int(entry.get())
        attempts = attempts + 1

        result = check_guess(number,guess)

        attempt_label.config(text="Attempts: " + str(attempts))
        if result == "Too High":
            message.config(text="Too High! Try again.")

        elif result == "Too Low":

            message.config(
                text="Too Low! Try again.")
        else:
            message.config(text="Correct! You Win!")
            guess_button.config(state="disabled")


    guess_button = tk.Button(
        root,
        text="GUESS",
        font=("Arial", 14),
        command=guess_number
    )

    guess_button.pack(pady=15)
    root.mainloop()