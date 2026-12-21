from tic_tac_toe import start_game
from snake_game import start_game_snake
from random_game import start_game_random
from rich import print
while True:1
    print()
    print("==================[bold blue] FUNPLAY [/bold blue]==================")
    print()
    print("""[bold blue]1[/bold blue]. TIC TAC GAME
[bold blue]2[/bold blue]. RANDOM CHOICE
[bold blue]3[/bold blue]. SNAKE GAME
[bold blue]4[/bold blue]. BACK
""")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        start_game()
    elif choice == 2:
        start_game_random()
    elif choice == 3:
         start_game_snake()
    elif choice== 4:
         print("[green]Thank U......[/green]")
         break     
    else:
          print("Invalid choice")