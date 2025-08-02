#we will make a dice roller, that will generate numbers between 1 - 6 using random,randint
#user can choose to roll again or exit


import random


print("""Menu:
1. Roll the dice
2. Exit""")

def ValidateInteger():
       
       while True:
            try:
                a = int(input("Enter your choice: "))
                return a
            except ValueError:
               print("Enter a valid integer: ")

def generate():
   
    choice = ValidateInteger()
    while True:
        if int(choice) == 1:
            number = random.randint(1,6)
            print("Number on your dice: ",number)
            choice = input("Enter your choice: ")
        elif int(choice) != 1 and int(choice) != 2:
            print("Invalid choice")
            choice = ValidateInteger()
        elif int(choice) == 2:
            break
    
        

    
generate()