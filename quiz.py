'''
First importing the modules.
the request module is to make python make HTTP calls to API
random module is to shuffle the questions and answers
html module to decode HTML entities into normal characters
'''

import requests
import random
import html

#The API URL
API_URL = "https://opentdb.com/api.php?amount=10&category=23&type=multiple"

#function that talks to the API and waints for the response
def fetch_questions():
    #request and response from the api 
    response = requests.get(API_URL)
    data = response.json() #converts the response into python dictionary
    return data["results"] #the questins are stored in the list called results

#quiz logic
def run_quiz(questions):
    score = 0
    for i, q in enumerate(questions, start=1): #q is a dictionary with keys questions,correct_answers and incorrect_answers
        question_text = html.unescape(q["question"])  #html.unescape() converts the HTML entities to normal form
        correct_ans = html.unescape(q["correct_answer"])
        #options line builds a single list of all possible answers then decodes each wrong answer in incorrect_answers and then appends the corrext answer at the end
        options = [html.unescape(a) for a in q["incorrect_answers"]] + [correct_ans]
        random.shuffle(options) #shuffles the options 

        print(f"\nQ{i}: {question_text}")
        for idx, option in enumerate(options, start=1):
            print(f" {idx}. {option}")

        #input validation
        while True:
            try:
                choice = int(input("Your answer (1-4): "))
                if 1 <= choice <= len(options):
                    break 
            except ValueError:
                pass
            print("Please enter a valid option number.")    

        #checking the answer
        if options[choice - 1 ] == correct_ans: 
            print("CORRECT!")
            score += 1
        else:
            print(f"Wrong Answer! The correct answer was : {correct_ans}")

    #The final score
    print(f"\nQuiz finished! Your score : {score}/{len(questions)}")

if __name__ == "__main__" :
    print("...LOADING...")
    questions = fetch_questions()
    run_quiz(questions)

 

    
