questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A) London", "B) Paris", "C) Berlin", "D) Madrid"],
        "answer": "B"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A) Earth", "B) Mars", "C) Jupiter", "D) Saturn"],
        "answer": "B"
    },
    {
        "question": "Who wrote 'To Kill a Mockingbird'?",
        "options": ["A) Harper Lee", "B) Mark Twain", "C) F. Scott Fitzgerald", "D) J.K. Rowling"],
        "answer": "A"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
        "answer": "D"
    },
    {
        "question": "Which gas do plants absorb from the atmosphere?",
        "options": ["A) Oxygen", "B) Carbon Dioxide", "C) Nitrogen", "D) Hydrogen"],
        "answer": "B"
    },
    {
        "question": "What is the smallest prime number?",
        "options": ["A) 0", "B) 1", "C) 2", "D) 3"],
        "answer": "C"
    },
    {
        "question": "Who painted the Mona Lisa?",
        "options": ["A) Vincent Van Gogh", "B) Pablo Picasso", "C) Leonardo da Vinci", "D) Claude Monet"],
        "answer": "C"
    },
    {
        "question": "In which year did the Titanic sink?",
        "options": ["A) 1905", "B) 1912", "C) 1918", "D) 1920"],
        "answer": "B"
    }
]

# Function to display the question and options
def display_question(question):
    print(question["question"])
    for option in question["options"]:
        print(option)

# Function to check if the user's answer is correct
def check_answer(question, user_answer):
    return user_answer.upper() == question["answer"]

# Function to run the quiz
def run_quiz(questions):
    score = 0
    for q in questions:
        display_question(q)
        user_answer = input("Your answer: ").strip().upper()  # Get user input

        # Check if the answer is correct
        if check_answer(q, user_answer):
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer was {q['answer']}.\n")

    # Display the final score
    print(f"Your final score is {score}/{len(questions)}.")

# Main execution point
if __name__ == "__main__":
    run_quiz(questions)


