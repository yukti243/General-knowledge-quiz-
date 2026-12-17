print ("LET's TEST YOUR GENERAL KNOWLEDGE")


score = 0

# Question 1
print("1. Which country invented Pizza?")
answer1 = input("Enter your answer").strip().lower()

if answer1 =="italy":
   score += 1

# Question 2
print("2. What is the currency used in Poland?")
answer2 = input("Enter your answer").strip().lower()

if answer2 =="zloty":
   score += 1

 # Question 3
print("3. When was Football manager created?")
answer3 = input("Enter your answer").strip().lower()

if answer3 =="1982":
   score += 1

# Question 4
print("4. What is the Warehouse SAHIL didn't get paid by ?")
answer4 = input("Enter your answer").strip().lower()

if answer4 =="primark":
   score += 1

print("you got " + str(score) + "/4")
