import tkinter as tk
from tkinter import messagebox
import random

class NumberGuessingGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Number Guessing Game")
        self.total_levels = 5
        self.level = 1
        self.target_number = self.generate_target_number()
        self.guesses_left = 10
        self.score = 0

        self.label = tk.Label(master, text="Pick a number between 1 and 100")
        self.label.pack(pady=10)

        self.entry = tk.Entry(master)
        self.entry.pack(pady=10)

        self.level_label = tk.Label(master, text=f"Level: {self.level}", font=("Helvetica", 16))
        self.level_label.pack(pady=10)

        self.result_label = tk.Label(master, text="")
        self.result_label.pack(pady=10)

        self.submit_button = tk.Button(master, text="Submit Guess", command=self.check_guess)
        self.submit_button.pack(pady=10)

        self.reset_button = tk.Button(master, text="Play Again", command=self.reset_game)
        self.reset_button.pack_forget()

        self.score_label = tk.Label(master, text=f"Score: {self.score}")
        self.score_label.pack(pady=10)

        self.start_level_message()

    def generate_target_number(self):
        return random.randint(1, 10 * self.level)

    def start_level_message(self):
        level_message = f"Welcome to Level {self.level}! The target number range is 1 to {10 * self.level}."
        self.level_label.config(text=level_message)
        self.master.after(3000, self.clear_level_message)

    def clear_level_message(self):
        self.entry.delete(0, tk.END)
        self.entry.focus_set()

    def check_guess(self):
        user_input = self.entry.get()

        if not user_input:
            self.result_label.config(text="You can't leave this space empty")
            return

        try:
            user_guess = int(user_input)
        except ValueError:
            self.result_label.config(text="Please enter a valid integer")
            return

        # Correct guess
        if user_guess == self.target_number:
            self.result_label.config(
                text=f"Congratulations! You guessed the correct number. Score: {self.calculate_score()}"
            )
            self.submit_button.config(state=tk.DISABLED)
            self.reset_button.pack(pady=10)

            if self.level < self.total_levels:
                self.master.after(1000, self.next_level_message)
            else:
                self.show_performance_feedback()
            return

        # Wrong guess
        self.guesses_left -= 1
        if self.guesses_left == 0:
            self.result_label.config(
                text=f"Sorry, you're out of guesses. The correct number was {self.target_number}."
            )
            self.submit_button.config(state=tk.DISABLED)
            self.reset_button.pack(pady=10)
            self.show_performance_feedback()
        else:
            hint = "Too low. Try again!" if user_guess < self.target_number else "Too high. Try again!"
            self.result_label.config(text=f"Incorrect! {hint} Guesses left: {self.guesses_left}")
            self.update_score_label()

    def calculate_score(self):
        score = self.guesses_left * 10 * self.level
        self.score += score
        self.update_score_label()
        return self.score

    def update_score_label(self):
        self.score_label.config(text=f"Score: {self.score}")

    def next_level_message(self):
        self.level += 1
        self.target_number = self.generate_target_number()
        self.guesses_left = 10
        self.submit_button.config(state=tk.NORMAL)
        self.level_label.config(text=f"Level: {self.level}")
        self.start_level_message()

    def show_performance_feedback(self):
        feedback = f"All levels completed! Your total score is {self.score}."
        messagebox.showinfo("Game Over", feedback)

    def reset_game(self):
        self.level = 1
        self.target_number = self.generate_target_number()
        self.guesses_left = 10
        self.label.config(text="Guess the number between 1 and 100:")
        self.result_label.config(text="")
        self.submit_button.config(state=tk.NORMAL)
        self.reset_button.pack_forget()
        self.score = 0
        self.update_score_label()
        self.level_label.config(text=f"Level: {self.level}")
        self.start_level_message()


if __name__ == "__main__":
    root = tk.Tk()
    game = NumberGuessingGame(root)
    root.mainloop()
