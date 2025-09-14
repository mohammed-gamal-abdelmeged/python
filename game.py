import tkinter as tk
import random

choices = ['Rock', 'Paper', 'Scissors']
user_score = 0
computer_score = 0

def play(user_choice):
    global user_score, computer_score
    computer_choice = random.choice(choices)
    computer_choice_label.config(text=f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        round_result_label.config(text="It's a tie!", fg="orange")
    elif (user_choice == 'Rock' and computer_choice == 'Scissors') or \
         (user_choice == 'Paper' and computer_choice == 'Rock') or \
         (user_choice == 'Scissors' and computer_choice == 'Paper'):
        round_result_label.config(text="You Win!", fg="green")
        user_score += 1
    else:
        round_result_label.config(text="Computer Wins!", fg="red")
        computer_score += 1

    score_label.config(text=f"You: {user_score} | Computer: {computer_score}")

def reset_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    score_label.config(text=f"You: {user_score} | Computer: {computer_score}")
    round_result_label.config(text="")
    computer_choice_label.config(text="")

root = tk.Tk()
root.title("Rock, Paper, Scissors")
root.geometry("400x350")
root.configure(bg="#1a1a1a")

title_label = tk.Label(root, text="Rock, Paper, Scissors", font=("Arial", 18, "bold"), fg="white", bg="#1a1a1a")
title_label.pack(pady=10)

button_frame = tk.Frame(root, bg="#1a1a1a")
button_frame.pack(pady=15)

rock_btn = tk.Button(button_frame, text="Rock", width=10, height=2, command=lambda: play('Rock'), bg="#3498db", fg="white")
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(button_frame, text="Paper", width=10, height=2, command=lambda: play('Paper'), bg="#2ecc71", fg="white")
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = tk.Button(button_frame, text="Scissors", width=10, height=2, command=lambda: play('Scissors'), bg="#e74c3c", fg="white")
scissors_btn.grid(row=0, column=2, padx=10)

computer_choice_label = tk.Label(root, text="", font=("Arial", 12), fg="white", bg="#1a1a1a")
computer_choice_label.pack(pady=5)

round_result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#1a1a1a")
round_result_label.pack(pady=5)

score_label = tk.Label(root, text=f"You: {user_score} | Computer: {computer_score}", font=("Arial", 14), fg="cyan", bg="#1a1a1a")
score_label.pack(pady=10)

control_frame = tk.Frame(root, bg="#1a1a1a")
control_frame.pack(pady=15)

reset_btn = tk.Button(control_frame, text="Reset Game", command=reset_game, bg="#9b59b6", fg="white", width=12)
reset_btn.grid(row=0, column=0, padx=10)

quit_btn = tk.Button(control_frame, text="Quit", command=root.destroy, bg="#c0392b", fg="white", width=12)
quit_btn.grid(row=0, column=1, padx=10)

root.mainloop()
