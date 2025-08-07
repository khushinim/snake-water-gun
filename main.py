'''
1 for snake,
-1 for water,
0 for gun
'''
import random

computer = random.choice([-1, 0, 1])  
your = input("Enter your turn (snake/water/gun): ").strip().lower()

dictChoice = {"snake": 1, "water": -1, "gun": 0}

computerChoice = [k for k, v in dictChoice.items() if v ==computer]
yourturn= dictChoice[your]


print(f"You chose: {your}, Computer chose: {computerChoice[0]}")

if(computer == -1 and yourturn == 1):
    print("You win! Snake drank the water.")
elif(computer == -1 and yourturn == 0):
    print("You lose! Gun sanks in the water.")
elif(computer == 1 and yourturn == 0):
    print("You win! Gun shots the snake.")
elif(computer == 1 and yourturn == -1):
    print("You lose! Snake drank the water.")
elif(computer == 0 and yourturn == -1):
    print("You win! Water sanks the gun.")
elif(computer == 0 and yourturn == 1):
    print("You lose! Gun shots the snake.")

elif(computer == yourturn):
    print("It's a tie! Both chose the same option.")

else:
    print("Invalid input! Please enter snake, water, or gun.")


