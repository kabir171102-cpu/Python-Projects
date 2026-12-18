def run_quiz():
    questions = [
        {
            "question" : "What is the capital of France?",
            "options" : ["A. Berlin", "B. Madrid", "C. Paris", "D. Rome"],
            "answer" : "C) Paris"
        },
        {
            "question" : "What is 77 + 33?",
            "options" : ["A. 100", "B. 110", "C. 120", "D. 130"],
            "answer" : "B) 110"
        },
        {
            "question" : "What is the largest planet in our solar system?",
            "options" : ["A. Earth", "B. Saturn", "C. Jupiter", "D. Uranus"],
            "answer" : "C) Jupiter"
        },
        {
            "question" : "Who wrote the play 'Romeo and Juliet'?",
            "options" : ["A. William Shakespeare", "B. Jane Austen", "C. Charles Dickens", "D. Mark Twain"],
            "answer" : "A) William Shakespeare"
        }

    ]

    score = 0


# enumerate function is used to get both index and question from the questions list.
# Ex- 
# for index, value in enumerate('a', 'b', 'c'):
#     print(index, value)
# The output will be:
# 0 a

    for index,q in enumerate(questions):
        # print(index, q)
        print(f"Question {index + 1}: {q['question']}")
        for option in q['options']:
            print(option)

        user_answer = input("Your answer (A, B, C, or D): ").strip().upper()
        if user_answer == q['answer'][0]:
            print("Correct!\n")
            score += 1

    print(f"Quiz completed! Your final score is: {score}/{len(questions)}")

run_quiz()