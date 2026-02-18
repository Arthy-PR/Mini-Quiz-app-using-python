🧠 Python Quiz Application
📌 Project Overview

This is a simple command-line Quiz Application built using Python.
The program displays multiple-choice questions, accepts user input, checks answers, and calculates the final score.

It is beginner-friendly and demonstrates basic Python concepts such as:

Lists and Dictionaries

Functions

Loops

Conditional Statements

User Input Handling

🚀 Features

Multiple-choice questions (MCQs)

Automatic answer validation

Score tracking

Displays correct answer for wrong responses

Final score summary at the end

🛠️ Technologies Used

Python 3.x

Command Line Interface (CLI)

📂 Project Structure
quiz_app.py   # Main Python file containing quiz logic
README.md     # Project documentation

📋 How It Works

Questions are stored in a list of dictionaries.

Each dictionary contains:

question

options

answer

The program:

Displays each question

Accepts user input (A, B, C, or D)

Checks if the answer is correct

Updates the score

After all questions are answered, the final score is displayed.

▶️ How to Run the Program
Step 1: Install Python

Make sure Python 3 is installed.

Check version:

python --version

Step 2: Save the File

Save the code as:

quiz_app.py

Step 3: Run the Program
python quiz_app.py

🧪 Sample Output
What is the capital of France?
A) London
B) Paris
C) Berlin
D) Madrid
Your answer: B
Correct!
...
Your final score is 3/8.

📚 Concepts Demonstrated
1️⃣ List of Dictionaries
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A) London", "B) Paris", "C) Berlin", "D) Madrid"],
        "answer": "B"
    }
]

2️⃣ Functions Used

display_question() → Displays question and options

check_answer() → Validates answer

run_quiz() → Controls quiz flow

🔮 Future Improvements

You can enhance this project by adding:

Input validation (prevent invalid answers)

Timer for each question

Random question order

Difficulty levels

Score percentage display

GUI using Tkinter

Database support

Web version using Flask or Django

🎯 Learning Outcome

After completing this project, you will understand:

How to structure a Python program

How to manage user input

How to create reusable functions

How to build a simple interactive application
