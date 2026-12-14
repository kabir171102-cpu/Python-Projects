import time
import random

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "A journey of a thousand miles begins with a single step.",
    "To be or not to be, that is the question."
]

def measure_accuracy(user_input, test_sentence):
    user_words = user_input.split()
    test_words = test_sentence.split()
    correct_words = sum(1 for u, t in zip(user_words, test_words) if u == t)
    accuracy = (correct_words / len(test_words)) * 100
    return accuracy

def typing_speed_test():
    test_sentence = random.choice(sentences)
    print("Type the following sentence as fast as you can:\n")
    print(test_sentence)

    input("\nPress Enter when you're ready to start...\n")
    start_time = time.time()    # measure the statrt time
    user_input = input("\nStart typing: \n")
    end_time = time.time()      # measure the end time
    time_taken = end_time - start_time
    time_take_in_minutes = time_taken / 60
    word_count = len(test_sentence.split(" "))

    accuracy = measure_accuracy(user_input, test_sentence)
    print("Results:")
    print(f"Time taken: {time_taken:.2f} seconds")
    print(f"Words typed: {word_count}")
    print(f"Typing speed: {word_count / time_take_in_minutes:.2f} words per minute")
    print(f"Accuracy: {accuracy:.2f}%")

typing_speed_test()
