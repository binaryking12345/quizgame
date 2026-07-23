import time
import random

# ============================
# QUIZ DATA
# ============================

quiz_data = {
    "General Knowledge": [
        {"q": "What is the capital of France?", "a": "paris"},
        {"q": "How many continents are there?", "a": "7"},
        {"q": "Which planet is known as the Red Planet?", "a": "mars"},
        {"q": "What is the largest ocean?", "a": "pacific"},
    ],
    "Science": [
        {"q": "What gas do plants breathe in?", "a": "carbon dioxide"},
        {"q": "What is H2O commonly known as?", "a": "water"},
        {"q": "What force pulls objects toward Earth?", "a": "gravity"},
        {"q": "What organ pumps blood?", "a": "heart"},
    ],
    "Math": [
        {"q": "What is 12 x 12?", "a": "144"},
        {"q": "What is the square root of 81?", "a": "9"},
        {"q": "Solve: 50 - 17", "a": "33"},
        {"q": "What is 7 + 8?", "a": "15"},
    ]
}

# ============================
# INTRO
# ============================

def intro():
    print("\n====================================")
    print("         WELCOME TO THE QUIZ")
    print("====================================")
    print("Hello Risan! Choose a category:")
    for i, cat in enumerate(quiz_data.keys(), 1):
        print(f"{i}. {cat}")
    print("====================================")

# ============================
# CATEGORY SELECTION
# ============================

def choose_category():
    while True:
        choice = input("Enter category number: ")
        if choice.isdigit() and 1 <= int(choice) <= len(quiz_data):
            return list(quiz_data.keys())[int(choice) - 1]
        print("Invalid choice, try again.")

# ============================
# QUIZ GAME
# ============================

def play_quiz(category):
    print(f"\nStarting quiz in: {category}")
    questions = quiz_data[category]
    random.shuffle(questions)

    score = 0
    total = len(questions)

    for q in questions:
        print("\n------------------------------------")
        print("Question:", q["q"])
        start = time.time()
        answer = input("Your answer: ").lower().strip()
        end = time.time()

        if answer == q["a"]:
            print("✔ Correct!")
            score += 1
        else:
            print(f"✘ Wrong! Correct answer is: {q['a']}")

        print(f"⏱ Time taken: {round(end - start, 2)} seconds")

    print("\n====================================")
    print("              RESULTS")
    print("====================================")
    print(f"Score: {score}/{total}")
    percentage = (score / total) * 100
    print(f"Percentage: {percentage:.2f}%")

    if percentage == 100:
        print("🔥 Perfect score, Risan! You're a legend!")
    elif percentage >= 75:
        print("💪 Great job, Risan!")
    elif percentage >= 50:
        print("🙂 Not bad, keep practicing!")
    else:
        print("😅 You can do better next time!")

# ============================
# PLAY AGAIN
# ============================

def play_again():
    while True:
        again = input("\nDo you want to play again? (yes/no): ").lower()
        if again in ["yes", "y"]:
            return True
        elif again in ["no", "n"]:
            return False
        print("Please type yes or no.")

# ============================
# MAIN PROGRAM
# ============================

while True:
    intro()
    category = choose_category()
    play_quiz(category)

    if not play_again():
        print("\nThanks for playing, Risan! See you next time.")
        break
