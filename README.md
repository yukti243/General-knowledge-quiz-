# General-knowledge-quiz-

## Overview 
This a quiz with four general knowledge questions.The quiz adds one point for each correct answer and displays the final score at the end . 

##Requirements 
1) Have Python 3 installed
2) A terminal (windows powershell or command prompt)

## How the code works 

-'if' statement compares the entered answers by the user with the answers written in the code. 
-The 'print()' function displays the title and question in the terminal to the user. 
-The 'score +=1' adds one point when the user gets an answer correct.
-The 'score = 0' makes variables which store the number of correct answers given by the user.
-The 'input()' function asks users to type a answer 

The format of the code is :

#Displays a question
print("3.When was football manager created?")

#Request and store an answer
answer1 = input("Enter your answer")

#If the user gets the correct answer it adds a point 
if answer =="1982":
    score += 1
The script repeats this patterns for all four question . 


##How the program runs 
- Python executes and reads the file
- The score is reset to 0
- The user is presented with question 1
- The user needs to enter an answer 
- The users entered answer is compared with the answer written in the code
- If the answers match ,the score goes up by 1
- After the fourth question the script prints the score out of 4



##Starting the quiz 
1) First open a terminal like window powershell
2) Then attach the file or the folder where the file is saved or navigate to a folder 
3) Then Run the python file by writing the command : python "General-knowledge-quiz"
4) Finally the quiz will start to present the user with questions 


## Playing the Quiz 

The quiz displays four questions one at a time 

1) Read the question
2) Types an answer after `Enter your answer `.
3) Press enter to submit the answer
4) continue until all four questions are answered


## Scoring 
Each correct answer earns one point 
