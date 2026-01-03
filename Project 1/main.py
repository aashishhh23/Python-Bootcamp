import random  

# Snake  = 1, Water  = -1, Gun  = 0
# yeh mapping hum dictionary mein rakhenge for easy conversion

youDict = {"s": 1, "w": -1, "g": 0}

# Computer ka random choice generate karna
computer_choice = random.choice([1, -1, 0])  
#  computer randomly snake, water ya gun choose karega

# User input lena
youstr = input("Enter your choice (s for snake, w for water, g for gun): ")
younum = youDict[youstr]

print(f"Computer chose: {computer_choice}, You chose: {younum}")

# Game logic
#  ab hum conditions check karenge ki kaun jeeta

if (computer_choice == younum):
    print("Game Draw!")  
  # dono same choice -> draw

elif (computer_choice == -1 and younum == 1):
    print("You Win! ")  
    #  Snake drinks water -> user wins

elif (computer_choice == -1 and younum == 0):
    print("You Lose! ")  
    #  Gun sinks in water -> computer wins

elif (computer_choice == 1 and younum == -1):
    print("You Lose! ")  
    #  Snake drinks water -> computer wins

elif (computer_choice == 1 and younum == 0):
    print("You Win! ")  
    #  Gun kills snake -> user wins

elif (computer_choice == 0 and younum == 1):
    print("You Lose! ")  
    #  Gun kills snake -> computer wins

elif (computer_choice == 0 and younum == -1):
    print("You Win! ")  
    #  Gun sinks in water -> user wins
