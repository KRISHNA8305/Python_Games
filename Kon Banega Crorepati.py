import random

# Questions, options, and answers
questions = [
    {
        "ques": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Venus", "Mars", "Jupiter"],
        "answer": "c"
    },
    {
        "ques": "Which is the largest ocean on Earth?",
        "options": ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"],
        "answer": "d"
    },
    {
        "ques": "The currency of Japan is?",
        "options": ["Won", "Yen", "Yuan", "Dollar"],
        "answer": "b"
    },
    {
        "ques": "Who is known as the 'Father of Computers'?",
        "options": ["Alan Turing", "Charles Babbage", "Bill Gates", "John von Neumann"],
        "answer": "b"
    },
    {
        "ques": "In which year did India gain independence?",
        "options": ["1942", "1947", "1950", "1962"],
        "answer": "b"
    },
    {
        "ques": "Which is the fastest land animal?",
        "options": ["Cheetah", "Tiger", "Horse", "Lion"],
        "answer": "a"
    },
    {
        "ques": "What is the capital of Australia?",
        "options": ["Sydney", "Melbourne", "Canberra", "Perth"],
        "answer": "c"
    },
    {
        "ques": "Who wrote the national anthem of India, 'Jana Gana Mana'?",
        "options": ["Bankim Chandra Chatterjee", "Rabindranath Tagore", "Mahatma Gandhi", "Subhas Chandra Bose"],
        "answer": "b"
    },
    {
        "ques": "Which is the smallest state in India by area?",
        "options": ["Goa", "Sikkim", "Tripura", "Manipur"],
        "answer": "a"
    },
    {
        "ques": "Who is known as the 'Missile Man of India'?",
        "options": ["C.V Raman", "Dr. A.P.J Abdul Kalam", "Homi J. Bhabha", "Vikram Sarabhai"],
        "answer": "b"
    }
]

rewards = [10000, 20000, 50000, 75000, 100000, 200000, 500000, 750000, 900000, 1000000]
earned = 0

print(" Welcome to KAUN BANEGA CROREPATI \n")

# Shuffle questions to make random order
random.shuffle(questions)

for i, q in enumerate(questions):
    print(f"\nQ{i+1}: {q['ques']}")
    print("Options:")
    print("(A)", q["options"][0])
    print("(B)", q["options"][1])
    print("(C)", q["options"][2])
    print("(D)", q["options"][3])

    ans = input("👉 Choose your answer (a/b/c/d): ").lower()

    if ans == q["answer"]:
        earned += rewards[i]
        print(f" Correct! You won Rs.{rewards[i]}")
        print(f" Total Earned: Rs.{earned}")
    else:
        print(" Wrong answer. You lost the game.")
        print(f" Final Winning Amount: Rs.{earned}")
        break

    # Ask if user wants to continue
    next_choice = input("Do you want to continue playing? (yes/no): ").lower()
    if next_choice != "yes":
        print(f"\n Congratulations! You take home Rs.{earned}")
        break
else:
    print(f"\n Amazing! You completed all questions and won Rs.{earned}")