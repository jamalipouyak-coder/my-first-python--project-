import sys
import random
your_input = input("/n/nplease enter a number:/n1 : stone/n2 : paper/n3 : scissors/n/n")

if your_input.isdigit() :
  your_choice = int(your_input)
your_input = int(input("enter a number 1, 2 or 3: "))
print("you must enter 1 or 2 or 3")
sys.exit()
computer_value = random.choice([1, 2, 3])
computer_choice = int(computer_value)

print("your choice is " + your_input + " computer choice is " + computer_value)

if your_choice == 1 and computer_choice ==3 :
 print("yoy win!") 
elif your_choice == 2 and computer_choice == 3 :
 print("you win!")
elif your_choice == 3 and computer_choice == 3 :
 print("you win!")
elif your_choice == computer_choice :
 print("tie game")
else:
 print("computer win!")





