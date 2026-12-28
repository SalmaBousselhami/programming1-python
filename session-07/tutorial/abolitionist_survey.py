# # Questions and the "Key" we use to store the objection in a dictionary
# questions = [
#     ("Is the slave trade morally indefensible?", "morality"), #tuples fiha elements 
#     ("Should the British Empire prioritize human rights over sugar profits?", "profits"),
#     ("Do you support the boycott of slave-produced sugar?", "boycott"),
#     ("Would you vote for immediate abolition?", "immediate"),
#     ("Is it true that the trade is 'contrary to the laws of God'?", "religion"),
#     ("Do you believe the middle passage is unnecessarily cruel?", "cruelty"),
#     ("Will you sign the petition for the 1792 session?", "petition")
# ]
# objections = {}
# name = input("Please enter your name.").title().strip()
# i = 0
# score = 0

# while i < len(questions):
#     question, category = questions[i]
#     answer = input(question + " (yes/no): ").lower().strip()

#     if answer == "yes":
#         score += 1
#     else:
#         objections[category] = "Negative/Unconvinced"

#     i += 1

# print(f"\n--- Final Report for MP {name} ---")
# print(f"Supporter Score: {score}/{len(questions)}")

# if score >= 6:
#     print(f"{name} is an ally.")
#     print("ACTION: Invite this MP to the secret planning meeting at the Clapham Sect immediately!")

# elif 4 <= score <= 5:
#     print(f'{name} is persuadable; Note: William, you still need to convince them on: {", ".join(objections.keys())}.')
#     print("ACTION: Sending report to William Wilberforce...")

# else:
#     print(f"{name} is an opponent")
#     print("RESULT: This person is a villain of history. Do not waste our limited pamphlets on them.")



    #mit verbesserungen: *********************************


# Questions and the "Key" we use to store the objection in a dictionary
# Each tuple contains: (question, category)
questions = [
    ("Is the slave trade morally indefensible?", "morality"),
    ("Should the British Empire prioritize human rights over sugar profits?", "profits"),
    ("Do you support the boycott of slave-produced sugar?", "boycott"),
    ("Would you vote for immediate abolition?", "immediate"),
    ("Is it true that the trade is 'contrary to the laws of God'?", "religion"),
    ("Do you believe the middle passage is unnecessarily cruel?", "cruelty"),
    ("Will you sign the petition for the 1792 session?", "petition")
]

# Empty dictionary to store the categories where the MP answers "no"
objections = {}

# Ask for the MP's name
# .title() makes the first letter of each word uppercase
# .strip() removes extra spaces at the beginning and end
name = input("Please enter your name: ").title().strip()

# i is the counter/index for the questions list
i = 0

# score counts how many times the MP answers "yes"
score = 0

# This flag tells us if the user wants to stop the survey early
quit_requested = False


# Repeat while there are still questions left
while i < len(questions):

    # Get the current tuple and unpack it into two variables
    # question = the full question
    # category = the topic/key, e.g. "morality"
    question, category = questions[i]

    # Ask the current question
    # .lower() converts YES / Yes / yEs to "yes"
    # .strip() removes extra spaces
    answer = input(question + " (yes/no/quit): ").lower().strip()

    # Input validation:
    # Keep asking until the user enters yes, no, or quit
    while answer not in ["yes", "no", "quit"]:
        answer = input(
            "Invalid input. Please enter yes, no, or quit: "
        ).lower().strip()

    # If the user types quit, stop the survey
    if answer == "quit":
        quit_requested = True
        break

    # If the answer is yes, increase the support score
    if answer == "yes":
        score += 1

    # If the answer is no, store the objection category
    elif answer == "no":
        objections[category] = "Negative/Unconvinced"

    # Move to the next question
    i += 1


# If the user quit before finishing
if quit_requested:
    print("Survey ended early.")

# Otherwise, show the final report
else:
    print(f"\n--- Final Report for MP {name} ---")
    print(f"Supporter Score: {score}/{len(questions)}")

    # 6-7 yes answers = ally
    if score >= 6:
        print(f"{name} is an ally.")
        print("ACTION: Invite this MP to the secret planning meeting at the Clapham Sect immediately!")

    # 4-5 yes answers = persuadable
    elif 4 <= score <= 5:
        print(
            f'{name} is persuadable; '
            f'Note: William, you still need to convince them on: '
            f'{", ".join(objections.keys())}.'
        )
        print("ACTION: Sending report to William Wilberforce...")

    # 0-3 yes answers = opponent
    else:
        print(f"{name} is an opponent.")
        print(
            "RESULT: This person is a villain of history. "
            "Do not waste our limited pamphlets on them."
        )





                     
