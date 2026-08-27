
list = []
points=0

print("Hello, Welcome to Speedy's Questionarie! Aboutttt Mission Impossible Fallout")
print("p.s your keyboard is case sensitive so please answer with the correct case")

print("Question 1: What is the name of the terrorist group in Mission: Impossible Fallout? ")
print("A. The Syndicate")
print("B. The Apostles")
print("C. The Red Hand")
print("D. Black Flag")
if input("Your answer: ") == "B":
    print("Correct!")
    points += 1
    list.append("The Apostles")
else:
    print("Incorrect! The correct answer is The Apostles.")



print("Question 2: How many plutonium cores does Ethan Hunt need to recover? ")
print("A. 2")
print("B. 3")
print("C. 4")
print("D. 5")
if input("Your answer: ") == "B":
    print("Correct!")
    points += 1
    list.append("3")
else:
    print("Incorrect! The correct answer is 3.")


print("Question 3: Which actor plays CIA agent August Walker? ")
print("A. Jeremy Renner")
print("B. Simon Pegg")
print("C. Henry Cavill")
print("D. Tom Hardy")

if input("Your answer: ") == "A":
    print("Correct!")
    points += 1
    list.append("Jeremy Renner")
else:
    print("Incorrect! The correct answer is Jeremy Renner.")


print("Question 4: Where does the final helicopter chase take place? ")
print("A. France")
print("B. Norway")
print("C. New Zealand")
print("D. Kashmir")

if input("Your answer: ") == "D":
    print("Correct!")
    points += 1
    list.append("Kashmir")
else:
    print("Incorrect! The correct answer is Kashmir.")


print("Question 5: Why does Ethan Hunt lose the plutonium at the beginning of the movie?")
print("A. He was captured by the Apostles")
print("B. The plutonium was stolen from IMF headquarters")
print("C. He chooses to save Luther instead of securing the plutonium")
print("D. Benji accidentally drops the plutonium")

if input("Your answer: ") == "C":
    print("Correct!")
    points += 1
    list.append("He chooses to save Luther instead of securing the plutonium")
else:
    print("Incorrect! The correct answer is He chooses to save Luther instead of securing the plutonium")

points = points * 20
print("You got " + str(points) + "% on the quiz!")

list = ', '.join(list)
print("Your answers were: " + ' '.join(list))


print("Thank you for playing my questionaire")
print("Play again? Y/N")

if input("Your answer: ") == "Y":
    print("Please restart the code again")
    
elif input("Your answer: ") == "N":
    print("Thank you, NOW GET OFF MY CODE!")
