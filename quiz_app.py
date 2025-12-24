"""
Quiz App Using API
------------------
Project Title : Quiz App Using API
Description   : Fetch questions from Open Trivia DB API,
                show quiz to user, calculate and display score.
Concepts Used :
- Classes (Question, Quiz)
- API GET request
- JSON parsing
- Loops and logic
API Used      : https://opentdb.com/api.php?amount=10

This project is written in a clean and beginner‑friendly way
so it is easy to read and understand.
"""

import requests
import html


class Question:
    """Represents a single quiz question"""

    def __init__(self, question_text, options, correct_answer):
        self.question_text = question_text
        self.options = options
        self.correct_answer = correct_answer

    def display(self):
        """Display question and options"""
        print("\n" + self.question_text)
        for index, option in enumerate(self.options, start=1):
            print(f"{index}. {option}")

    def is_correct(self, user_choice):
        """Check if user's answer is correct"""
        try:
            return self.options[user_choice - 1] == self.correct_answer
        except IndexError:
            return False


class Quiz:
    """Manages the quiz flow"""

    def __init__(self):
        self.questions = []
        self.score = 0

    def fetch_questions(self, amount=10):
        """Fetch questions from Open Trivia Database API"""
        url = f"https://opentdb.com/api.php?amount={amount}&type=multiple"
        response = requests.get(url)
        data = response.json()

        for item in data['results']:
            question_text = html.unescape(item['question'])
            correct_answer = html.unescape(item['correct_answer'])
            incorrect_answers = [html.unescape(ans) for ans in item['incorrect_answers']]

            options = incorrect_answers + [correct_answer]
            options.sort()

            question = Question(question_text, options, correct_answer)
            self.questions.append(question)

    def start(self):
        """Start the quiz"""
        print("===== Welcome to the Quiz App =====")

        for question in self.questions:
            question.display()

            try:
                user_choice = int(input("Enter your choice (1‑4): "))
            except ValueError:
                print("Invalid input! Moving to next question.")
                continue

            if question.is_correct(user_choice):
                print("Correct! ✅")
                self.score += 1
            else:
                print(f"Wrong ❌ Correct answer: {question.correct_answer}")

        self.show_score()

    def show_score(self):
        """Display final score"""
        print("\n===== Quiz Finished =====")
        print(f"Your Score: {self.score} / {len(self.questions)}")


# Main Program
if __name__ == "__main__":
    quiz = Quiz()
    quiz.fetch_questions(amount=10)
    quiz.start()
