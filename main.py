print("      WELCOME TO CS111 QUIZ GAME")

#Student Information

student_name = input("What is your name? ").strip()

#Validate student name
while student_name == "":
    print("Name cannot be empty. Please enter your name.")
    student_name = input("What is your name? ").strip()

#Stusent ID 
student_id = input("Please enter your student ID: ").strip()

#Validate student ID
while student_id == "":
    print("Student ID cannot be empty.")
    student_id = input("Please enter your student ID: ").strip()

print(f"Welcome {student_name} to CS111 Hardware Quiz!")
print(f"Student ID: {student_id}")

#Initializing score
score =  0  

print(" QUIZ QUESTIONS ")

#Question 1

question_1 = input(
    "\n1. What componet of a computer connects all"
" the other components with electrical circuits? "
).strip().lower()

if question_1 == "motherboard" or question_1 == "mother board":
    print("Question 1:Correct! ✅")
    score += 1
else:
    print("Question 1: Incorrect! ❌")
    print("Correct answer: Motherboard")

#Question 2

question_2 = input(
    "\n2. Which part of the PC is used for display purposes? " 
).strip().lower()

if question_2 == "monitor" or question_2 == "screen":
    print("Question 2:Correct! ✅")
    score += 1
else:
    print("Question 2: Incorrect! ❌")
    print("Correct answer: Monitor")

#Question 3 

question_3 = input(
    "\n3. HDD is along-term storage device."
    "What is another type of a long-termstorage device"
).strip().lower()

if question_3 == "ssd" or question_3 == "solid state drive":
    print("Question 3:Correct! ✅")
    score += 1
else:
    print("Question 3: Incorrect! ❌")
    print("Correct answer: SSD  or Solid State Drive")

#Question 4

while True:
    try:
        question_4 = int(input(
            "\n4. How many bits make up a byte? "
        ))
        break
    except ValueError:
        print("Invalid input. Please enter a number.")

if question_4 == 8:
    print("Question 4:Correct! ✅")
    score += 1
else:
    print("Question 4: Incorrect! ❌")
    print("Correct answer: 8")

# Question 5

question_5 = input(
    "\n5. Which component of a PC is known to be volatile? "
).strip().lower()

if question_5 == "ram" or question_5 == "random access memory":
    print("Question 5: Correct! ✅")
    score = score + 1
else:
    print("Question 5: Incorrect! ❌")
    print("Correct answer: RAM")

#Final Results 

print(" QUIZ RESULTS ")

print(f"Student Name: {student_name}")
print(f"Studen ID: {student_id}")

#Calculation of Percentage Score

percentage = (score / 5) * 100

print(f"Your final score is : {score}/5")
print(f"Percentage Score: {percentage:.2f}%")

#Perfomance Feedback

if score == 5:
    print("You are a Hardware shark! 🦈🏆")
elif score >= 3 and score <=4:
    print("Excellent work! Keep it up! 🎉")
else:
    print("Keep on practicing ad come for office ours!!!")

if score >=3 and percentage >= 60:
    print("Congratulations! You have passed the test. 🎉")
else:
    print("You were unable to pass the test. Please try again.")

print("Thank you for taking the CS111 Hardware Quiz!")

