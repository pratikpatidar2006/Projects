import tkinter as tk
from .timer import start_timer, stop_timer

def start_game():
    root=tk.Tk()
    root.title("Tic Tac Toe")
    root.geometry("500x600")

    player="X"
    buttons=[]
    timer=start_timer()

    title=tk.Label(root,text="TIC TAC TOE",font=("Arial",24,"bold"))
    title.pack(pady=20)

    message=tk.Label(root,text="Player X Turn",font=("Arial",16))
    message.pack(pady=10)

    board=tk.Frame(root)
    board.pack(pady=20)

    def check_winner():
        
        positions=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        
        for a,b,c in positions:
            
            if buttons[a]["text"]!="" and buttons[a]["text"]==buttons[b]["text"]==buttons[c]["text"]:
                return buttons[a]["text"]
            
        if all(button["text"]!="" for button in buttons):
            return "Draw"
        
        return None

    def click(button):
        nonlocal player
        if button["text"]!="":
            return
        button.config(text=player)
        winner=check_winner()
        if winner:
            total_time=stop_timer(timer)
            show_result(winner,total_time)
            return
        if player=="X":
            player="O"
        else:
            player="X"
        message.config(text="Player "+player+" Turn")

    def show_result(winner,total_time):
        
        for button in buttons:
            button.config(state="disabled")

        result=tk.Toplevel(root)
        result.title("Game Result")
        result.geometry("400x400")

        if winner=="Draw":
            
            tk.Label(result,text="Game Draw",font=("Arial",24,"bold")).pack(pady=30)
            tk.Label(result,text="Nobody Wins!",font=("Arial",18)).pack(pady=10)
        elif winner=="X":
            
            tk.Label(result,text="Player X win",font=("Arial",24,"bold")).pack(pady=20)
            tk.Label(result,text="Player O lose",font=("Arial",18)).pack(pady=10)
            tk.Label(result,text="Congratulations!",font=("Arial",18)).pack(pady=10)
        else:
            
            tk.Label(result,text="Player O win",font=("Arial",24,"bold")).pack(pady=20)
            tk.Label(result,text="Player X lose",font=("Arial",18)).pack(pady=10)
            tk.Label(result,text="Congratulations!",font=("Arial",18)).pack(pady=10)

        tk.Label(result,text="Time: "+str(total_time)+" seconds",font=("Arial",16)).pack(pady=10)
        tk.Button(result,text="PLAY AGAIN",font=("Arial",14),command=lambda:play_again(result)).pack(pady=15)

    def play_again(result):
        
        nonlocal player,timer
        result.destroy()
        player="X"
        timer=start_timer()
        
        for button in buttons:
            button.config(text="",state="normal")
        message.config(text="Player X Turn")

    for i in range(9):
        
        button=tk.Button(board,text="",font=("Arial",30),width=4,height=2)
        button.config(command=lambda b=button:click(b))
        button.grid(row=i//3,column=i%3,padx=5,pady=5)
        buttons.append(button)

    root.mainloop()
