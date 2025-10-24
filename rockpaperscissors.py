import random
valid_choice = ['rock' , 'paper' , 'scissors']

computer_choice = random.choice(valid_choice)

user_choice = input ("Enter 'rock,' 'paper,' or 'scissors.'\n").lower().strip()
if user_choice not in valid_choice:
    print ("Invalid input. Try again.")

if user_choice == 'rock' and computer_choice == 'scissors':
    print (f"Computer chose {computer_choice}. You're the WINNER!")
elif user_choice == 'rock' and computer_choice == 'paper':
    print (f"Computer chose {computer_choice}. You lose.")
elif user_choice == 'rock' and computer_choice == 'rock':
    print (f"Computer chose {computer_choice}. It's a tie! Try again.")
elif user_choice == 'paper' and computer_choice == 'rock':
    print (f"Computer chose {computer_choice}. You're the WINNER!")
elif user_choice == 'paper' and computer_choice == 'scissors':
    print (f"Computer chose {computer_choice}. You lose.")
elif user_choice == 'paper' and computer_choice == 'paper':
    print (f"Computer chose {computer_choice}. It's a tie! Try again.")   
elif user_choice == 'scissors' and computer_choice == 'paper':
    print (f"Computer chose {computer_choice}. You're the WINNER!")
elif user_choice == 'scissors' and computer_choice == 'rock':
    print (f"Computer chose {computer_choice}. You lose.")
elif user_choice == 'scissors' and computer_choice == 'scissors':
    print (f"Computer chose {computer_choice}. It's a tie! Try again.")         
   











