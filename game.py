
import tkinter as tk
from tkinter import messagebox
from questions import questions


class Game:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Ultimate Quiz Game")
        self.root.geometry("700x500")
        self.root.configure(bg="#10172A")
        self.root.resizable(False, False)

        self.score = 0
        self.current = 0

        self.title = tk.Label(
            self.root,
            text="ULTIMATE QUIZ",
            font=("Arial", 27, "bold"),
            bg="#10172A",
            fg="#00D9FF"
        )
        self.title.pack(pady=25)

        self.score_label = tk.Label(
            self.root,
            text="Score: 0",
            font=("Arial", 14, "bold"),
            bg="#10172A",
            fg="white"
        )
        self.score_label.pack()

        self.question_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 18, "bold"),
            bg="#10172A",
            fg="white",
            wraplength=600
        )
        self.question_label.pack(pady=35)

        self.buttons = []

        for i in range(4):
            btn = tk.Button(
                self.root,
                text="",
                font=("Arial", 13, "bold"),
                width=35,
                bg="#263653",
                fg="white",
                activebackground="#00D9FF",
                command=lambda x=i: self.check_answer(x)
            )
            btn.pack(pady=7)
            self.buttons.append(btn)

        self.show_question()

    def show_question(self):
        if self.current >= len(questions):
            self.finish()
            return

        q = questions[self.current]
        self.question_label.config(
            text=f"Question {self.current + 1}: {q['question']}"
        )

        for i, option in enumerate(q["options"]):
            self.buttons[i].config(text=option)

    def check_answer(self, choice):
        q = questions[self.current]

        if q["options"][choice] == q["answer"]:
            self.score += 1

        self.score_label.config(text=f"Score: {self.score}")
        self.current += 1
        self.show_question()

    def finish(self):
        for btn in self.buttons:
            btn.destroy()

        self.question_label.config(
            text=f"QUIZ COMPLETED!\n\nYour Score: {self.score}/{len(questions)}"
        )

        self.score_label.config(text="Well Done!")

        tk.Button(
            self.root,
            text="EXIT GAME",
            font=("Arial", 14, "bold"),
            bg="#00D9FF",
            command=self.root.destroy
        ).pack(pady=30)

    def start(self):
        self.root.mainloop()
