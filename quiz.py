quiz = {
    "What is the capital of France?": "Paris",
    "How many legs does a spider have?": "8",
    "What is the largest ocean on Earth?": "Pacific",
    "Which planet is known as the Red Planet?": "Mars"
}


correct_answers = 0
wrong_answers = 0

print("--- Welcome to the Quiz Game! ---\n")


for question, correct_answer in quiz.items():
   
    user_answer = input(f"{question} ")
    
   
    if user_answer.strip().lower() == correct_answer.lower():
        print("Correct! 🎉\n")
        correct_answers += 1
    else:
        print(f"Wrong. The correct answer was {correct_answer}.\n")
        wrong_answers += 1


total_questions = len(quiz)
score_percentage = (correct_answers / total_questions) * 100

print("--- Quiz Finished! ---")
print(f"Final Score: {score_percentage:.1f}%")
print(f"Number of correct answers: {correct_answers}")
print(f"Number of wrong answers: {wrong_answers}")
